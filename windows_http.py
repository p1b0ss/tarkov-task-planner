"""Windows TLS transport for public Tarkov data; no redirects or TLS bypass.

curl.exe/schannel 偶尔会在网络抖动时握手失败，而纯 Python 的 OpenSSL 栈往往仍能
连上。所以先用 curl，失败后再用同样的请求走 Python 的 TLS 栈兜底。
"""
import io
import ssl
import subprocess
import tempfile
import urllib.request
from pathlib import Path
from urllib.error import HTTPError, URLError


class Response(io.BytesIO):
    def __init__(self, body, url):
        super().__init__(body)
        self.url = url

    def geturl(self):
        return self.url


def _curl(request, timeout):
    url = request.full_url
    args = ['curl.exe', '--silent', '--show-error', '--noproxy', '*',
            '--proto', '=https', '--max-time', str(timeout), '--connect-timeout', '10',
            '--retry', '2', '--retry-delay', '1', '--retry-all-errors',
            '--max-filesize', '64000000', '--write-out', '\n%{http_code}']
    work = Path(__file__).parent / 'work'
    work.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=work, delete=False) as output:
        output_path = Path(output.name)
    try:
        result = subprocess.run(args + ['--output', str(output_path), url], capture_output=True,
                                timeout=timeout * 3 + 10, creationflags=subprocess.CREATE_NO_WINDOW)
        if result.returncode:
            raise URLError(url + ': ' + result.stderr.decode('utf8', errors='replace').strip())
        body = output_path.read_bytes()
    finally:
        output_path.unlink(missing_ok=True)
    status = result.stdout.strip()
    code = int(status)
    if code != 200:
        raise HTTPError(url, code, 'Public data request failed', {}, None)
    return Response(body, url)


def _python_tls(request, timeout):
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}),
        urllib.request.HTTPSHandler(context=ssl.create_default_context()),
    )
    with opener.open(request, timeout=timeout) as response:
        return Response(response.read(), response.geturl())


def urlopen(request, timeout=35):
    try:
        return _curl(request, timeout)
    except HTTPError:
        raise
    except (URLError, OSError, subprocess.SubprocessError) as curl_error:
        try:
            return _python_tls(request, timeout)
        except HTTPError:
            raise
        except (URLError, OSError) as tls_error:
            raise URLError(
                f'{request.full_url}: curl: {curl_error}; python-tls: {tls_error}'
            ) from tls_error
