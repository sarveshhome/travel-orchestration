import {useState} from 'react';
import {Plane,Hotel,CarFront,Send,Sparkles,BrainCircuit,Database,ShieldCheck} from 'lucide-react';
const API=import.meta.env.VITE_API_BASE_URL||'http://localhost:8000';
type Msg={role:'user'|'assistant';content:string;tools?:string[]};
export default function App(){
 const [msgs,setMsgs]=useState<Msg[]>([{role:'assistant',content:'Welcome! I am your AI travel assistant. Tell me your destination, dates and whether you need flights, hotels or a rental car. This local demo uses mock providers.'}]);
 const [input,setInput]=useState('');const [busy,setBusy]=useState(false);const [cid]=useState(()=>crypto.randomUUID());
 async function send(text=input){if(!text.trim()||busy)return;setMsgs(p=>[...p,{role:'user',content:text}]);setInput('');setBusy(true);
  try{const r=await fetch(API+'/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:text,user_id:'demo-user',conversation_id:cid})});const d=await r.json();if(!r.ok)throw Error(d.detail||'API error');setMsgs(p=>[...p,{role:'assistant',content:d.reply,tools:(d.tool_calls||[]).map((x:any)=>x.tool)}]);}
  catch(e){setMsgs(p=>[...p,{role:'assistant',content:'Backend connection error: '+String(e)+'. Check http://localhost:8000/health'}]);}finally{setBusy(false)}}
 return <div className="shell"><header><div className="brand"><span className="logo"><Plane/></span><div><b>VoyageAI</b><small>Agentic Travel Planner</small></div></div><span className="demo">● Demo environment</span></header>
 <main><aside><label>YOUR AI TRAVEL CONCIERGE</label><h1>Where will your next journey take you?</h1><p>Plan smarter with a team of specialized AI travel agents.</p><h4>EXPLORE SERVICES</h4>
 <button className="service" onClick={()=>send('Find flights from Delhi to London')}><Plane/> <span><b>Flights</b><small>Search airline options</small></span></button>
 <button className="service" onClick={()=>send('Find a 4-star hotel in London for 5 nights')}><Hotel/><span><b>Hotels</b><small>Discover your stay</small></span></button>
 <button className="service" onClick={()=>send('Find a rental car in London')}><CarFront/><span><b>Car rentals</b><small>Compare vehicles</small></span></button>
 <section className="architecture"><b><Sparkles size={15}/> POWERED BY AGENTIC AI</b><p><BrainCircuit/> DeepSeek + Orchestrator</p><p><Database/> RAG + Qdrant</p><p><ShieldCheck/> MCP + Guardrails</p><small>Redis memory · PostgreSQL memory</small></section><footer>Learning project · Mock travel providers only</footer></aside>
 <section className="chat"><div className="chathead"><div><label>TRAVEL ASSISTANT</label><h2>Plan your journey</h2></div><span className="online">● Assistant online</span></div>
 <div className="messages"><div className="date">YOUR CONVERSATION</div>{msgs.map((m,i)=><div className={'line '+m.role} key={i}>{m.role==='assistant'&&<span className="bot"><Sparkles size={15}/></span>}<div className={'bubble '+m.role}><small>{m.role==='assistant'?'VOYAGE AI':'YOU'}</small><div>{m.content}</div>{m.tools?.length? <div className="tools">{m.tools.map(t=><span key={t}>✓ {t}</span>)}</div>:null}</div></div>)}{busy&&<div className="working">Coordinating travel agents and MCP tools…</div>}</div>
 <div className="compose"><div className="suggest"><button onClick={()=>send('Plan a 5-day trip from Delhi to London for two passengers')}>✦ Plan a London trip</button><button onClick={()=>send('What should I know about baggage policies?')}>✦ Ask about baggage</button><button onClick={()=>send('Find flights, hotels and a rental car in London')}>✦ Compare options</button></div><form onSubmit={e=>{e.preventDefault();send()}}><textarea value={input} onChange={e=>setInput(e.target.value)} onKeyDown={e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();send()}}} placeholder="Tell me about the trip you have in mind…"/><button disabled={!input.trim()||busy}><Send size={18}/></button></form><small>AI suggestions may be inaccurate. Verify travel details with providers.</small></div>
 </section></main></div>
}
