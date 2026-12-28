import json, re
from openai import AsyncOpenAI
import cohere
from backend.app.core.config import settings
from backend.app.mcp_client import TravelMCPClient

SYSTEM = ("You are a safe travel assistant. Use supplied tools only. Search tools are read-only. "
          "Never claim a booking or payment succeeded unless a tool confirms it. "
          "Booking and payment require explicit user confirmation. Never request card details. "
          "Travel search data is mock demo data unless stated otherwise.")

class Orchestrator:
    def __init__(self, rag, memory):
        self.rag, self.memory = rag, memory
        if settings.cohere_api_key:
            self.llm = "cohere"
            self.cohere_client = cohere.AsyncClientV2(api_key=settings.cohere_api_key)
        elif settings.deepseek_api_key:
            self.llm = "deepseek"
            self.client = AsyncOpenAI(api_key=settings.deepseek_api_key, base_url=settings.deepseek_base_url)
        else:
            self.llm = None

    def _demo_calls(self, text, names):
        t = text.lower(); calls = []
        if any(w in t for w in ["flight","fly","airline","delhi","london"]) and "search_flights" in names:
            calls.append(("search_flights", {"origin":"Delhi","destination":"London","date":"2027-01-15"}))
        if "hotel" in t and "search_hotels" in names:
            calls.append(("search_hotels", {"destination":"London","nights":5}))
        if any(w in t for w in ["car","rental","vehicle"]) and "search_cars" in names:
            calls.append(("search_cars", {"destination":"London"}))
        if any(w in t for w in ["baggage","luggage","policy","visa","cancel"]) and "search_travel_knowledge" in names:
            calls.append(("search_travel_knowledge", {"query":text}))
        return calls

    async def chat(self, text, user_id, conversation_id, db):
        history = self.memory.history(conversation_id)
        prefs = self.memory.preferences(db, user_id)
        sources = self.rag.search(text, 3) if any(w in text.lower() for w in ["baggage","luggage","policy","visa","cancel"]) else []
        context = "\nUser preferences: " + json.dumps(prefs) if prefs else ""
        if sources: context += "\nRetrieved knowledge: " + json.dumps(sources)
        messages = [{"role":"system","content":SYSTEM+context}, *history[-10:], {"role":"user","content":text}]
        logs=[]; answer=""
        async with TravelMCPClient() as mcp:
            tools = await mcp.list_tools()
            names = {t.name for t in tools}
            schemas = [{"type":"function","function":{"name":t.name,"description":t.description or t.name,"parameters":t.inputSchema}} for t in tools]
            if self.llm == "cohere":
                cohere_tools = [{"type":"function","function":{"name":t.name,"description":t.description or t.name,"parameters":t.inputSchema}} for t in tools]
                for _ in range(settings.max_tool_iterations):
                    response = await self.cohere_client.chat(
                        model=settings.cohere_model, messages=messages,
                        tools=cohere_tools, temperature=0.2)
                    msg = response.message
                    messages.append({"role":"assistant","content": msg.content or "",
                                     **(({"tool_calls": [{"id":tc.id,"type":"function","function":{"name":tc.function.name,"arguments":json.dumps(tc.function.arguments) if isinstance(tc.function.arguments, dict) else (tc.function.arguments or "{}")}} for tc in msg.tool_calls]} if msg.tool_calls else {}))})
                    if not msg.tool_calls:
                        answer = (msg.content[0].text if isinstance(msg.content, list) else msg.content) or "I could not create a response."
                        break
                    for tc in msg.tool_calls:
                        name = tc.function.name
                        raw = tc.function.arguments or {}
                        args = json.loads(raw) if isinstance(raw, str) else raw
                        if name not in names: result = "Tool not registered."
                        elif name in {"create_booking","process_payment","cancel_booking"} and not args.get("user_confirmed"):
                            result = "GUARDRAIL: ask user for explicit confirmation before this action."
                        else:
                            output = await mcp.call_tool(name, args)
                            result = str([getattr(c,"text",str(c)) for c in output.content])
                            logs.append({"tool":name,"arguments":args,"result":result})
                        messages.append({"role":"tool","tool_call_id":tc.id,"content":result})
                if not answer: answer = "Tool-call limit reached. Please refine your request."
            elif self.llm == "deepseek":
                for _ in range(settings.max_tool_iterations):
                    response = await self.client.chat.completions.create(model=settings.deepseek_model,
                        messages=messages, tools=schemas, tool_choice="auto", temperature=0.2)
                    msg = response.choices[0].message
                    messages.append(msg.model_dump(exclude_none=True))
                    if not msg.tool_calls:
                        answer = msg.content or "I could not create a response."
                        break
                    for call in msg.tool_calls:
                        name = call.function.name; args = json.loads(call.function.arguments or "{}")
                        if name not in names: result = "Tool not registered."
                        elif name in {"create_booking","process_payment","cancel_booking"} and not args.get("user_confirmed"):
                            result = "GUARDRAIL: ask user for explicit confirmation before this action."
                        else:
                            output = await mcp.call_tool(name,args)
                            result = str([getattr(c,"text",str(c)) for c in output.content])
                            logs.append({"tool":name,"arguments":args,"result":result})
                        messages.append({"role":"tool","tool_call_id":call.id,"content":result})
                if not answer: answer = "Tool-call limit reached. Please refine your request."
            else:
                outputs=[]
                for name,args in self._demo_calls(text,names)[:settings.max_tool_iterations]:
                    result=await mcp.call_tool(name,args)
                    value=" ".join(getattr(c,"text",str(c)) for c in result.content)
                    outputs.append(f"{name}: {value}"); logs.append({"tool":name,"arguments":args,"result":value})
                answer=("Demo results (mock provider data):\n\n"+"\n\n".join(outputs)+
                        "\n\nAdd a DeepSeek API key for LLM-driven intent understanding and dynamic tool selection."
                        if outputs else "Welcome! Tell me your destination and whether you need flights, hotels or a rental car. Demo mode is active.")
        history.extend([{"role":"user","content":text},{"role":"assistant","content":answer}])
        self.memory.save_history(conversation_id,history)
        return {"reply":answer,"tool_calls":logs,"sources":sources}
