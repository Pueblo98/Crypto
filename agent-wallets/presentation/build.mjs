// Rebuild the editable slides with a local installation of the Codex presentation runtime.
import fs from 'node:fs/promises';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.dirname(here);
const runtime = process.env.ARTIFACT_DEPENDENCIES || path.join(os.homedir(), '.cache/codex-runtimes/codex-primary-runtime/dependencies');
const skill = process.env.PRESENTATIONS_SKILL || path.join(os.homedir(), '.codex/plugins/cache/openai-primary-runtime/presentations/26.1130.10127/skills/presentations');
const require = createRequire(path.join(runtime, 'node/node_modules/runtime.cjs'));
const { Presentation, PresentationFile } = await import(pathToFileURL(require.resolve('@oai/artifact-tool')).href);
const { defineLayoutSlot, fillLayoutSlot } = await import(pathToFileURL(path.join(skill, 'container_tools/native_layout_slots.mjs')).href);
const { makeSpeakerNotesParagraphs, applyPresentationChartFont } = await import(pathToFileURL(path.join(skill, 'container_tools/artifact_tool_utils.mjs')).href);
const out = process.argv[2] || path.join(here, 'draft.pptx');
const p = Presentation.create({slideSize:{width:1280,height:720}});
const c = {ink:'#133B37', body:'#243E39', muted:'#4A625B', teal:'#146F65', copper:'#AB552F',
           paper:'#FAF8F3', mint:'#DDEDE3', faint:'#EEF2EC', rule:'#CDD7CF', white:'#FFFFFF'};
const font='Arial';
const noLine={fill:'none',width:0};
const geom=(left,top,width,height)=>({left,top,width,height});
const style=(points, color=c.ink, bold=false)=>({fontSize:`${points}pt`,typeface:font,color,bold,insets:0,verticalAlignment:'top'});
function label(s,name,text,x,y,w,h,points,opts={}) {
  const z=s.shapes.add({name,geometry:'textbox',position:geom(x,y,w,h),fill:'none',line:noLine});
  z.text=text; z.text.style={...style(points,opts.color||c.ink,opts.bold||false),italic:opts.italic||false,alignment:opts.align||'left'};
  return z;
}
function block(s,name,x,y,w,h,fill) {
  return s.shapes.add({name,geometry:'rect',position:geom(x,y,w,h),fill,line:noLine});
}
const master=p.masters.add('Research');
const layout=p.layouts.add('Research slide');layout.setParentLayoutId(master.id);
const titleSlot=defineLayoutSlot(layout,{name:'Title',type:'title',index:0,position:geom(64,46,1152,77),style:style(33,c.ink,true)});
const subSlot=defineLayoutSlot(layout,{name:'Subtitle',type:'subtitle',index:1,position:geom(65,132,1148,79),style:style(18,c.muted)});
const sourceSlot=defineLayoutSlot(layout,{name:'Source',type:'body',index:2,position:geom(66,668,1150,38),style:{...style(10.5,c.muted),italic:true}});
const coverLayout=p.layouts.add('Cover');coverLayout.setParentLayoutId(master.id);
const titleCover=defineLayoutSlot(coverLayout,{name:'Title',type:'title',index:0,position:geom(59,134,552,256),style:style(41.5,c.white,true)});
const subCover=defineLayoutSlot(coverLayout,{name:'Subtitle',type:'subtitle',index:1,position:geom(64,422,522,120),style:style(21,'#D6EBDF')});
function slide(title,subtitle,source) {
  const s=p.slides.add({layoutId:layout.id}); s.background.fill=c.paper;
  fillLayoutSlot(s,titleSlot,title);fillLayoutSlot(s,subSlot,subtitle);fillLayoutSlot(s,sourceSlot,source);return s;
}
function heading(s,txt,x,y,w) {return label(s,'Panel heading',txt,x,y,w,42,19.5,{bold:true});}
function body(s,txt,x,y,w,h=90){return label(s,'Explanation',txt,x,y,w,h,18.5,{color:c.body});}
function metric(s,val,caption,x,y,w,pts=41){label(s,'Measure',val,x,y,w,83,pts,{bold:true,color:c.teal});body(s,caption,x,y+85,w,110);}
function table(s,rows,x,y,widths,height,points=17.5,numberCols=[]) {
  const total=widths.reduce((a,b)=>a+b,0);
  const t=s.tables.add({rows:rows.length,columns:widths.length,left:x,top:y,width:total,height,
    columnWidths:widths,values:rows});
  t.styleOptions={headerRow:false,bandedRows:false};
  t.borders.assign({fill:c.paper,width:1,style:'solid'});
  for(let i=0;i<rows.length;i++){
    t.rows[i].height=height/rows.length;
    for(let j=0;j<widths.length;j++){
      const a=t.getCell(i,j);a.fill=i===0?c.ink:(i%2===1?c.faint:c.paper);
      a.text.style={...style(i===0?points-.5:points,i===0?c.white:c.body,i===0),alignment:numberCols.includes(j)?'right':'left',verticalAlignment:'middle'};
    }
  }return t;
}
function bar(s,{x=68,y=222,w=752,h=365,categories,series,format,legend=false,min=0,max,step}){
  // A seven-decimal chart snapshot stays well inside Excel's precision.
  const chartSeries=series.map(item=>({...item,values:item.values.map(v=>Number(v.toFixed(7)))}));
  const chart=s.charts.add('bar',{position:geom(x,y,w,h),categories,series:chartSeries,hasLegend:legend,
    barOptions:{direction:'column',grouping:'clustered',gapWidth:68},
    chartFill:c.paper,plotAreaFill:c.paper,chartLine:noLine,plotAreaLine:noLine,
    legend:{position:'top',textStyle:{typeface:font,fontSize:'13.5pt',fill:c.ink}},
    xAxis:{textStyle:{typeface:font,fontSize:'13pt',fill:c.body},tickLabelPosition:'low',line:{fill:c.rule,width:1}},
    yAxis:{min,max,majorUnit:step,numberFormatCode:format,textStyle:{typeface:font,fontSize:'12pt',fill:c.muted},majorGridlines:{fill:c.rule,width:1}},
    dataLabels:{showValue:true,position:'outEnd',numberFormatCode:format,numberFormatSourceLinked:false,textStyle:{typeface:font,fontSize:'14pt',bold:true,fill:c.ink}}});
  applyPresentationChartFont(chart,{fontFamily:font});return chart;
}
// CSVs used below contain no embedded newlines. This parser preserves quoted fields containing commas.
function parseRow(s){return [...s.matchAll(/(?:^|,)(?:"((?:[^"]|"")*)"|([^,]*))/g)].map(m=>(m[1]??m[2]).replaceAll('""','"'));}
async function csv(name){const [header,...lines]=(await fs.readFile(path.join(root,'results',name),'utf8')).trimEnd().split(/\r?\n/);const keys=parseRow(header);return lines.map(l=>Object.fromEntries(parseRow(l).map((v,i)=>[keys[i],v])));}
const bands=await csv('amount_bands.csv'), ranks=await csv('recipients.csv'), sims=await csv('simulation_summary.csv');
const val=(k,market='Base case',owner='Concentrated ownership')=>Number(sims.find(r=>r.market===market&&r.ownership===owner&&r.metric===k).mean);
const fixed=(n,d=2)=>n.toFixed(d);
const cover=p.slides.add({layoutId:coverLayout.id});cover.background.fill=c.ink;
cover.images.add({blob:new Uint8Array(await fs.readFile(path.join(here,'cover.jpg'))),contentType:'image/jpeg',alt:'Illustration of a robot gripper lowering a copper coin into a teal purse',fit:'cover',position:geom(624,0,656,720)});
fillLayoutSlot(cover,titleCover,'Who earns when\nan AI agent gets\na wallet?');fillLayoutSlot(cover,subCover,'Stablecoin payments, service income and the people who own the agents');
label(cover,'Date','Cryptography seminar, December 2026',64,639,552,45,14,{italic:true,color:'#CEE5D8'});
{
  const s=slide('How an agent pays for one API call','The owner funds a wallet and sets its spending rules. The agent can then authorize an eligible purchase.','Sources: x402 Foundation, HTTP 402. EIP-3009. Coinbase, x402 and Agentic Wallets launch announcements.');
  const cells=[['Buyer requests data','The seller quotes a price, token and recipient in an HTTP 402 response.'],['Wallet signs','The signed terms bind the payer, recipient and amount. A nonce can be used once.'],['Facilitator settles','The relayer submits the authorization on Base. The seller returns the result and receipt.']];
  cells.forEach(([h,t],i)=>{const x=66+i*385;label(s,'Sequence',String(i+1),x,231,65,58,32,{color:c.copper,bold:true});heading(s,h,x,303,354);body(s,t,x,361,343,170);});
  block(s,'Timeline background',66,563,1144,64,c.mint);label(s,'Timeline','May 2025  x402 launches                         February 2026  Coinbase launches Agentic Wallets',85,579,1115,45,18,{bold:true});
}
{
  const s=slide('Five small purchases left public receipts','On December 7, 2026 at 12:02 UTC, one service-testing monitor reported five Base transfers it had checked on-chain.','Source: vet402, latest settled transactions. All five seller-supplied transaction hashes are in the research report.');
  table(s,[['Service tested','Displayed price'],['Jungbub search','$0.010'],['ClawdMkt page metadata','$0.010'],['PubChem property lookup','$0.005'],['GitHub Actions cost check','$0.005'],['BaltiCheck search','$0.005']],66,226,[442,205],327,17.5,[1]);
  metric(s,'$0.035','Total across the five purchases',775,243,418);
  body(s,'The monitor deliberately bought these services to test them. Repeat customer demand remains unknown.',775,429,420,150);
}
{
  const s=slide('Most requests were below one US cent at par','Of 979 Base USDC authorization calls, 880 used listed Coinbase relayers in three sampled windows during August and September 2026.','Sources: x402-census and the x402scan relayer registry. The archive records requested amounts and omits execution receipts.');
  bar(s,{categories:['<0.01','0.01 to <0.10','0.10 to <1','1 or more'],series:[{name:'Share of calls',values:bands.map(x=>+x.call_share_pct/100),fill:c.teal},{name:'Share of requested USDC',values:bands.map(x=>+x.value_share_pct/100),fill:c.copper}],legend:true,format:'0.0%',max:1,step:.2});
  label(s,'Axis units','Amount requested per call (USDC)',180,596,540,36,14,{align:'center',color:c.muted});
  metric(s,'0.005386','Median amount requested, in USDC',853,248,354,33.5);
  body(s,'Six requests of at least 1 USDC account for 61.3% of all requested value.',853,445,355,130);
}
{
  const s=slide('The busiest address ranked second by value','These two recipient addresses show how the ranking changes when we count calls or add up their requested amounts.','Source: class calculations from the 880 matched authorizations. Seventy-one intended recipient addresses appeared.');
  const pair=[ranks.reduce((a,b)=>+a.calls>=+b.calls?a:b),ranks[0]];
  bar(s,{categories:['Most calls (0xe90300…)','Most value (0x68396b…)'],series:[{name:'Share of calls',values:pair.map(r=>+r.call_share_pct/100),fill:c.teal},{name:'Share of requested USDC',values:pair.map(r=>+r.value_share_pct/100),fill:c.copper}],legend:true,format:'0.0%',max:.8,step:.2});
  metric(s,'17.084 USDC','Requested across 33 calls to the largest payee by value',840,250,367,32);
  body(s,'Restrict the sample to requests below 1 USDC and the largest payee’s share falls from 56.6% to 27.0%.',840,449,368,150);
}
{
  const s=slide('Who is behind the addresses?','Two independent data sources explain why the wealth hypothesis is plausible and still untested.','Sources: Ling et al., How Agentic Is Agentic Commerce? (2026, preprint). Federal Reserve, Distributional Financial Accounts, 2026 Q2.');
  heading(s,'Base settlement records',66,237,525);metric(s,'63.78%','Share classified as internal to linked wallet groups in a study of 136.7 million settlements',66,302,534);
  body(s,'Another 21.20% were self-payments or closed loops. The remaining 15.02% had unresolved attribution.',66,478,529,135);
  block(s,'Column divider',625,235,2,360,c.rule);heading(s,'US household ownership',678,237,525);metric(s,'88.1%','Share of US household corporate equities and mutual fund shares held by the wealthiest tenth',678,302,520);
  body(s,'Connecting an agent business to this distribution requires information about its actual owners.',678,501,515,120);
}
{
  const s=slide('Which customers buy because agents enter?','A manual lookup costs the customer $0.08. An agent offers an equally useful lookup for $0.04.','Source: class simulation assumptions. Each day, 160 potential requests compete for 100 agent slots.');
  table(s,[['Willing to pay','Manual only','Agent slot available'],['$0.02','No purchase','No purchase'],['$0.05','No purchase','New purchase'],['$0.12','Buys manually','Switches to agent']],66,236,[206,246,280],262,17.5);
  heading(s,'30 model days',864,242,325);body(s,'Each agent can serve one job a day. It costs $0.015 per job plus $0.01 per agent-day.',864,298,333,190);
  body(s,'We compare the same customers in both markets over 300 runs.',68,556,1100,74);
}
{
  const s=slide('Agents earn $44.30 as manual suppliers lose $34.35','In the model, agents serve 1,827 new purchases and take over 1,145 existing jobs on average.','Source: class simulation, 300 paired runs of 30 days. Buyer surplus measures willingness to pay less price. Amounts are model dollars.');
  const ks=['buyer_gain','agent_profit','displaced_manual_margin'];bar(s,{x:66,y:238,w:725,h:339,categories:['Buyers’ surplus','Agent owners’ profit','Manual providers’ margin'],series:[{name:'Change in model dollars',values:ks.map(k=>val(k)),fill:c.teal,points:[{idx:2,fill:c.copper}]}],format:'$0.00;−$0.00',min:-50,max:90,step:25});
  metric(s,'+$9.95','Change in total producer income after displaced manual margin',831,242,376);
  body(s,'Buyers benefit when a service becomes affordable or when they pay less for one they already used.',831,452,373,150);
}
{
  const s=slide('Ownership changes who gets the profit','Both cases use the same agents and customers. The initially wealthiest ten households begin with 52.63% of the 100 households’ wealth.','Source: class simulation, mean of 300 paired runs. These are assumed ownership patterns for 100 households.');
  table(s,[['Ownership rule','Top ten’s share\nof agent profit','Top ten’s closing\nwealth share'],['One agent per household',`${fixed(val('top_profit_share_pct','Base case','One agent each'))}%`,`${fixed(val('top_end_wealth_pct','Base case','One agent each'))}%`],['Top ten own 70 agents',`${fixed(val('top_profit_share_pct'))}%`,`${fixed(val('top_end_wealth_pct'))}%`]],66,245,[419,346,375],211,18.5,[1,2]);
  heading(s,'Why the wealth share falls with equal ownership',67,510,1110);body(s,'The initial top ten earn cash in both cases. With one agent each, the other 90 earn more relative to their starting wealth.',67,558,1104,78);
}
{
  const s=slide('Demand and costs can erase the profit','Each case shows mean fleet profit over 30 model days. We vary demand or the cost per job.','Source: class simulation. Weak demand cuts potential requests from 160 to 40 per day. Higher running cost raises variable cost from $0.015 to $0.035 per job.');
  const markets=['Base case','Weak demand','Higher running cost'];bar(s,{x:68,y:238,w:731,h:344,categories:markets,series:[{name:'Agent profit',values:markets.map(m=>val('agent_profit',m)),fill:c.teal,points:[{idx:1,fill:c.copper},{idx:2,fill:c.copper}]}],format:'$0.00;−$0.00',min:-20,max:60,step:20});
  metric(s,'40 jobs/day','Base-case break-even for the entire fleet',846,251,355,35.5);
  body(s,'Each paying job contributes $0.025 toward $1 per day of standby costs.',846,448,363,135);
}
{
  const s=slide('Would a two-dollar agent purse grow?','The proposed trial awaits instructor approval. The example uses a fictional ledger.','Source: proposed trial protocol and illustrative offline ledger. The example uses a one-to-one USDC to dollar accounting convention.');
  heading(s,'Proposed service',66,235,535);body(s,'Offer a CSV quality report for 0.10 USDC. Give the agent a 2 USDC purse for 48 hours and log independent orders, refunds and input costs.',66,301,530,208);
  body(s,'Record zero orders if nobody buys.',66,536,525,85);
  heading(s,'Illustrative reconciliation',668,235,525);
  table(s,[['Outcome','Example'],['Closing wallet','2.06 USDC'],['After outside compute','+$0.04'],['After valuing owner time','−$0.04']],668,299,[348,189],228,17,[1]);
}
{
  const s=slide('What can we say about wealth?','Our evidence supports a route from service payments to owner income. The real-world distribution of that income remains open.','Sources: public payment samples, class simulation and the original project hypothesis.');
  heading(s,'What we observed',66,236,520);body(s,'A monitor paid for small digital services. In the block samples, a few addresses accounted for much of the requested value.',66,304,516,180);
  heading(s,'What the model explains',678,236,521);body(s,'Buyers gain $64.07 in surplus. Owners earn $44.30. Concentrated ownership sends most of that profit to the initially wealthiest households.',678,304,524,180);
  block(s,'Closing question background',66,522,1140,96,c.mint);label(s,'Next evidence','To test who gets richer, link independent sales to merchant costs, ownership shares and the owners’ prior wealth.',86,544,1100,72,19.5,{bold:true});
}
const talk=await fs.readFile(path.join(root,'docs/speaker-script.md'),'utf8');
const sections=[...talk.matchAll(/^## (\d{2}) · [^\n]+\n\n([\s\S]*?)\n\nSources: ([^\n]+)/gm)];
if(sections.length!==p.slides.items.length)throw Error('Speaker-script and slide counts differ');
for(let i=0;i<sections.length;i++){
  const sources=[...sections[i][3].matchAll(/\[([^\]]+)\]\(([^)]+)\)/g)].map(m=>`${m[1]} — ${m[2]}`);
  if(i===0)sources.push('Cover illustration generated with OpenAI ImageGen for this presentation.');
  p.slides.items[i].speakerNotes.text=makeSpeakerNotesParagraphs({cues:[sections[i][2].trim()],sources});
}
await fs.mkdir(path.dirname(out),{recursive:true});await (await PresentationFile.exportPptx(p)).save(out);
console.log(`Exported ${p.slides.items.length} slides to ${out}`);
