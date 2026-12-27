import {pipeline,TextStreamer} from "https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.7.5";
let gen;
onmessage=async({data})=>{
  try{
    if(data.type==="load"){
      gen=await pipeline("text-generation","HuggingFaceTB/SmolLM2-135M-Instruct",{dtype:"q8",device:"wasm",
        progress_callback:p=>{if(p.status==="progress")postMessage({type:"status",text:`${p.file}: ${Math.round(p.progress)}%`})}});
      postMessage({type:"ready"});
    }else{
      const streamer=new TextStreamer(gen.tokenizer,{skip_prompt:true,skip_special_tokens:true,
        callback_function:t=>postMessage({type:"token",text:t})});
      await gen([{role:"user",content:data.text}],{max_new_tokens:150,do_sample:false,repetition_penalty:1.2,streamer});
      postMessage({type:"done"});
    }
  }catch(e){postMessage({type:"error",text:String(e.message||e)})}
};
