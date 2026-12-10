/* Evidence-aware deployment planning. Pure calculations; no command execution or device access. */
(function(root,factory){const api=factory();if(typeof module==="object"&&module.exports)module.exports=api;else root.HarDeployment=api;})(globalThis,function(){
"use strict";
const REFERENCES={"cuda":"SRC-0347","rocm":"SRC-0348","vllm":"SRC-0349"};
function number(v,name,min=0){if(typeof v!=="number"||!Number.isFinite(v)||v<min)throw Error(name+" 无效");return v;}
function pos(v,name){number(v,name);if(v===0)throw Error(name+" 必须大于0");return v;}
function integer(v,name){if(!Number.isSafeInteger(v)||v<1)throw Error(name+" 必须为正整数");return v;}
function version(v){if(typeof v!=="string"||!/^\d+(?:\.\d+){1,3}$/.test(v))return null;const a=v.split(".").map(Number);return a.every(n=>Number.isSafeInteger(n)&&n>=0)?a:null;}
function compare(a,b){const x=version(a),y=version(b);if(!x||!y)return null;for(let i=0;i<Math.max(x.length,y.length);i++){const d=(x[i]||0)-(y[i]||0);if(d)return Math.sign(d);}return 0;}
function compatibility(x){
  if(!["cuda12-minor","rocm7-mi300a","vllm0112-rocm","other"].includes(x.rule))throw Error("未知规则");
  const unknown=(reason,source)=>({state:"UNKNOWN",reason,source,scope:"only listed rule; not complete deployment compatibility"});
  const outcome=(pass,reason,source)=>({state:pass?"PREREQUISITE_MET":"PREREQUISITE_NOT_MET",reason,source,scope:"only listed rule; not complete deployment compatibility"});
  if(x.rule==="cuda12-minor"){if(x.platform!=="linux-x86_64")return unknown("此历史条目仅适用Linux x86-64",REFERENCES.cuda);const c=compare(x.driver,"525.60.13");if(c===null)return unknown("缺少可比较的驱动版本",REFERENCES.cuda);return outcome(c>=0,"仅核对CUDA12.x minor compatibility最低驱动；不代表特性、PTX或设备可运行",REFERENCES.cuda);}
  if(x.rule==="rocm7-mi300a"){const os=["Ubuntu 24.04","Ubuntu 22.04","RHEL 9.6","RHEL 9.4","RHEL 8.10","SLES 15 SP7","Debian 12","Rocky Linux 9"];if(x.gpu!=="MI300A"||!x.os)return unknown("仅涵盖ROCm 7.0.0 MI300A发行版条件",REFERENCES.rocm);return outcome(os.includes(x.os),"仅发行版名称条件；须核对确切内核和驱动，未列发行版不代表其他ROCm版本不支持",REFERENCES.rocm);}
  if(x.rule==="vllm0112-rocm"){const a=compare(x.rocm,"6.3"),b=compare(x.torch,"2.8.0");if(a===null||b===null)return unknown("ROCm或torch版本不完整",REFERENCES.vllm);return outcome(a>=0&&b>=0,"仅vLLM 0.11.2 AMD安装文档的最低版本条件；GPU/OS/wheel/模型另审",REFERENCES.vllm);}
  return unknown("没有对应版本化规则，不能从硬件名称推断兼容",null);
}
function network(x){
  const nodes=integer(x.nodes,"节点数"),links=integer(x.links,"每节点链路数"),nic=pos(x.nicGbps,"网卡速率"),sw=pos(x.portGbps,"交换机端口"),ports=integer(x.switchPorts,"交换机可用端口"),eff=pos(x.eff,"有效率"),message=number(x.messageGB,"数据GB"),fabric=pos(x.fabricGbps,"交换机单方向聚合容量");
  if(eff>1)throw Error("有效率不能超过1");
  const portDemand=nodes*links;if(!Number.isSafeInteger(portDemand))throw Error("端口需求超出范围");
  const linkGbps=Math.min(nic,sw),aggregatePerNode=links*linkGbps,aggregatePorts=portDemand*linkGbps;
  const res={portDemand,portsRemaining:ports-portDemand,portBudget:portDemand>ports?"INSUFFICIENT":"SCENARIO_SUFFICIENT",linkGbps,oneLinkGBs:linkGbps/8,perNodeNominalGBs:aggregatePerNode/8,fabricNominalRatio:aggregatePorts/fabric,oneLinkTransferSeconds:message/(linkGbps/8*eff),note:"假定交换机单方向聚合容量口径一致；多链路聚合需要应用和拓扑支持，单流不自动取得聚合速率；未核验RDMA、线缆、模块、交换机缓冲或实际通信。"};
  if(Object.values(res).some(v=>typeof v==="number"&&!Number.isFinite(v)))throw Error("结果超出范围");return res;
}
function buildPlan(x){
 const model=String(x.model||"").trim();if(!model||model.length>120)throw Error("模型标识必填，最多120字符");
 const replicas=integer(x.replicas,"副本数"),shards=integer(x.shards,"每副本设备"),capacity=pos(x.availableGB,"每设备实际可用GB"),weight=number(x.weightsGB,"权重GB"),kv=number(x.kvGB,"单副本KV GB"),reserve=number(x.reserveGB,"每设备预留GB"),factor=pos(x.imbalance,"分片不均衡比例");
 if(factor<1)throw Error("不均衡比例至少1");const devices=replicas*shards;if(!Number.isSafeInteger(devices))throw Error("设备数量超出范围");
 const rankGB=(weight+kv)/shards*factor+reserve;const headroom=capacity-rankGB;if(!Number.isFinite(rankGB)||!Number.isFinite(headroom))throw Error("预算超出范围");
 return {schema_version:1,status:"candidate-design-not-deployable",model,devices,replicas,shards,rankGB,headroomGB:headroom,capacityState:headroom>=0?"SCENARIO_WITHIN_BUDGET":"SCENARIO_OVER_BUDGET",requiredChecks:["冻结模型revision与权重文件哈希","核对每rank实际分片、复制、峰值与可用容量","验证OS/驱动/运行时/引擎/算子/量化","核对网络拓扑与故障域","使用合规数据和固定负载验证质量及请求级性能","另行审批部署、真实实验及回滚"],note:"均匀分片乘不均衡系数是假设，不代表任何TP/PP/EP具体实现；不生成生产命令。"};
}
return {compatibility,network,buildPlan,compare};});