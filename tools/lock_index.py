"""把目錄頁原始檔加密成根目錄的 index.html。
用法：python3 tools/lock_index.py 原始檔.html 金鑰檔.json [新密碼檔]
原始檔、金鑰檔、密碼都不能放進這個公開的 repo。沒給新密碼檔時沿用原密碼。
"""
import sys, os, json, base64, re
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
N = 600000
b = lambda x: base64.b64encode(x).decode()
src, kf = sys.argv[1:3]
if len(sys.argv) > 3:
    pw = re.sub(r'[^a-z0-9]', '', open(sys.argv[3]).read().lower())
    assert len(pw) >= 12, '密碼太短'
    key, salt, iv = os.urandom(32), os.urandom(16), os.urandom(12)
    kek = PBKDF2HMAC(hashes.SHA256(), 32, salt, N).derive(pw.encode())
    K = dict(key=b(key), salt=b(salt), wiv=b(iv), wrap=b(AESGCM(kek).encrypt(iv, key, None)))
    json.dump(K, open(kf, 'w'))
K = json.load(open(kf))
iv = os.urandom(12)
data = AESGCM(base64.b64decode(K['key'])).encrypt(iv, open(src, 'rb').read(), None)
D = dict(iv=b(iv), data=b(data))
if not K.get('cloud'):  # 金鑰檔有 "cloud": true 時，密碼只由後台核對（旅程總表的「密碼」分頁）
    D.update(n=N, salt=K['salt'], wiv=K['wiv'], wrap=K['wrap'])
pub = json.dumps(D)
here = os.path.dirname(os.path.abspath(__file__))
page = open(os.path.join(here, 'lock_page.html'), encoding='utf-8').read().replace('/*DATA*/null', pub)
open(os.path.join(here, '..', 'index.html'), 'w', encoding='utf-8').write(page)
