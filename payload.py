import urllib.request, ssl, re, json
ctx=ssl.create_default_context()
ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
ur = [
"https://www.oracle.com/cloud/free/",
"https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm",
"https://docs.github.com/en/codespaces/overview",
"https://cloud.google.com/shell/docs/features",
"https://huggingface.co/docs/hub/spaces-overview",
"https://www.koyeb.com/pricing",
"https://render.com/pricing",
"https://fly.io/docs/about/pricing/",
"https://railway.com/pricing",
"https://replit.com/pricing",
"https://glitch.com/pricing",
"https://aws.amazon.com/free/free-tier-faqs/",
"https://aws.amazon.com/cloud9/",
"https://www.gitpod.io/pricing",
"https://lightning.ai/pricing",
"https://cocalc.com/pricing",
"https://paiza.cloud/en/",
"https://instabox.sh/",
]
pat = re.compile(r'(\d+(?:\.\d+)?\s?(?:GB|GiB|MB|MiB|vCPU|OCPU|cores?|hours?|minutes?))', re.I)
for u in ur:
    try:
        req=urllib.request.Request(u, headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36'})
        html=urllib.request.urlopen(req, timeout=25, context=ctx).read().decode('utf-8','ignore')
        t=re.sub(r'<script.*?</script>|<style.*?</style>',' ',html,flags=re.S)
        t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'&nbsp;',' ',t); t=re.sub(r'\s+',' ',t)
        print('URL', u, 'STATUS 200 LEN', len(t))
        for k in ['RAM','memory','Always Free','free tier','vCPU','hours']:
            for m in re.finditer(r'.{0,90}'+k+r'.{0,90}', t, re.I):
                s=m.group(0).strip()
                if pat.search(s):
                    print('  >', s[:220])
                    break
    except Exception as e:
        print('URL', u, 'ERR', str(e)[:150])
