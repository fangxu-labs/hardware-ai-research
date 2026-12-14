"""Real local Chromium UI smoke; never deploy, use credentials, or exercise production hardware."""
import contextlib, functools, http.server, json, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
@contextlib.contextmanager
def serve():
    srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Quiet,directory=str(ROOT/"site")))
    thread=threading.Thread(target=srv.serve_forever,daemon=True);thread.start()
    try:yield "http://127.0.0.1:"+str(srv.server_port)
    finally:srv.shutdown();srv.server_close();thread.join()

def checks(page,base):
    def open_page(path):
        response=page.goto(base+path,wait_until="load")
        assert response and response.ok,path
    def text(id):return page.locator("#"+id).inner_text()
    def click(id):page.locator("#"+id).click()
    def layout(path):
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2"),"horizontal page overflow: "+path
    prefix="/tools/browser/"
    open_page(prefix+"capacity.html")
    page.locator("#w-params").fill("70000000000")
    page.locator("#w-dtype").select_option("bf16")
    page.locator("#w-meta").fill("0");page.locator("#w-tied").fill("0")
    page.locator("#k-family").select_option("gqa");page.locator("#k-layers").fill("80")
    page.locator("#k-kv").fill("8");page.locator("#k-dim").fill("128")
    page.locator("#k-dtype").select_option("bf16");page.locator("#k-batch").fill("16")
    page.locator("#k-seq").fill("4096");page.locator("#k-window").fill("0")
    page.locator("#c-act").fill("0");page.locator("#c-res").fill("2000000000")
    click("w-run");click("k-run");click("c-run")
    expected=70_000_000_000*2+2*80*8*128*2*16*4096+2_000_000_000
    assert json.loads(text("c-out"))["total"]["bytes"]==expected,text("c-out")
    page.locator("#w-params").fill("");click("w-run")
    assert text("c-out")=="—",text("c-out")
    layout("capacity")
    open_page(prefix+"compare.html")
    page.locator('input[value="HW-0001"]').check();click("run")
    assert "至少选择 2 个硬件" in text("err")
    page.locator('input[value="HW-0002"]').check();click("run")
    assert page.locator("#out table").count()==1 and not text("err")
    page.locator("#hardwareSearch").fill("MI350X")
    assert "匹配 1 项" in text("searchSummary") and "已选 2 项" in text("searchSummary")
    assert page.locator("#pick label:visible").count()==1
    assert int(text("hardwareCount"))==page.locator("#pick input").count()
    layout("compare")
    open_page(prefix+"fit.html")
    assert page.locator("#model option").count()>=31
    page.locator("#model").select_option("MDL-0001");page.locator("#hw").select_option("HW-0001")
    page.locator("#batch").fill("16");click("run")
    assert "名义预算满足" in text("verdict")
    page.locator("#window").fill("2048");click("run")
    assert "无法判定" in text("verdict")
    layout("fit")
    open_page(prefix+"planning.html");click("runCost");assert "CNY" in text("costOut")
    click("runNet");assert "0.2" in text("netOut")
    page.locator("#eff").fill("0");click("runNet");assert "输入错误" in text("netOut")
    layout("planning")
    open_page(prefix+"catalog.html");page.locator("#q").fill("英伟达")
    assert page.locator("#results article").count()>0
    page.locator("#kind").select_option("infrastructure")
    page.locator("#q").fill("400G")
    page.locator("#category").select_option("switch")
    assert page.locator("#results article").count()==3
    assert "CRS812" in text("results") and "400" in text("results")
    assert page.locator("#results a[href^='https://']").count()>=3
    page.locator("#kind").select_option("modalities")
    page.locator("#q").fill("语音识别")
    expected=page.evaluate('window.HarCatalog.modalities.filter(x=>JSON.stringify(x).includes("语音识别")).map(x=>x.name)')
    assert {"openai/whisper-large-v3","openai/whisper-small","facebook/wav2vec2-base-960h"}<=set(expected)
    assert page.locator("#results article h3").all_inner_texts()==expected[:30]
    assert "非商业许可审查" in text("results")
    page.locator("#status").select_option("unfrozen-model-card")
    assert "whisper-small" in text("results") and "whisper-large-v3" not in text("results")
    page.locator("#status").select_option("")
    page.locator("#q").fill("不存在的型号XYZ")
    assert page.locator("#results article").count()==0
    layout("catalog")
    open_page(prefix+"resources.html")
    for b in page.locator("#forms button").all():b.click()
    assert "情景训练天" in page.locator("#forms pre").nth(0).inner_text()
    assert "16" in page.locator("#forms pre").nth(2).inner_text()
    layout("resources")
    open_page(prefix+"deployment.html");click("compat-run");assert "PREREQUISITE_MET" in text("compat-out")
    click("net-run");assert json.loads(text("net-out"))["linkGbps"]==200
    click("plan-run");assert json.loads(text("plan-out"))["rankGB"]==48
    layout("deployment")
    open_page(prefix+"benchmarks.html")
    assert page.locator("#results article").count()==4
    page.locator("#reportA").select_option("BENCH-0003")
    page.locator("#reportB").select_option("BENCH-0005")
    click("compareReports");assert "0.7679" in text("comparison") and "设备数量相同" in text("comparison")
    click("exportCsv");assert "source_revision" in page.locator("#csv").input_value() and "BENCH-0003" in page.locator("#csv").input_value()
    page.locator("#count").select_option("8")
    assert page.locator("#results article").count()==3
    page.locator("#scenario").select_option("Offline")
    assert "101,527" in page.locator("#results").inner_text()
    page.locator("#count").select_option("")
    page.locator("#benchmark").select_option("deepseek-r1")
    page.locator("#scenario").select_option("Server")
    assert page.locator("#results article").count()==1 and "18,592.2" in text("results")
    page.locator("#scenario").select_option("Interactive")
    assert page.locator("#results article").count()==0
    assert page.locator("#compareReports").is_disabled()
    assert page.locator("#csv").input_value()==""
    layout("benchmarks")
    open_page("/academy/practice.html");page.locator("#track").select_option("L01")
    page.locator("#Q01").fill("14");click("submit");assert "正确 1/19" in text("score")
    assert int(text("questionCount"))==133
    layout("practice")
    open_page("/academy/learning.html")
    page.get_by_label("K01-01 学习状态").select_option("practiced")
    assert "自报练习 1 项" in text("summary")
    click("export");assert json.loads(page.locator("#record").input_value())["progress"]["K01-01"]=="practiced"
    page.locator("#record").fill('{"version":1,"progress":{"bad":"read"}}');click("restore")
    assert "读取失败" in text("message")
    layout("learning")
    open_page("/research/rag-evaluation/")
    expect(page.locator(".arithmatex .katex").first).to_be_visible()
    assert page.locator(".katex-error").count()==0
    layout("math")
    return 11
def main():
    if not (ROOT/"site/index.html").exists():raise SystemExit("Build site first.")
    with serve() as base,sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True)
        for width in (1280,360):
            ctx=browser.new_context(viewport={"width":width,"height":900})
            blocked=[];errors=[]
            def route(r):
                if r.request.url.startswith(base+"/"):r.continue_()
                else:blocked.append(r.request.url);r.abort()
            ctx.route("**/*",route)
            page=ctx.new_page();page.on("pageerror",lambda e:errors.append(str(e)))
            count=checks(page,base)
            assert not errors,errors
            assert not blocked,blocked
            print("PASS: Chromium",width,"px",count,"page flows; no page errors or remote requests")
            ctx.close()
        browser.close()
if __name__=="__main__":main()
