"""Tải trọng số từ bản phát hành chính thức, kiểm tra trước khi sử dụng."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def missing_models(root=ROOT):
    """Trả những tệp thiếu hoặc sai kích thước/SHA; không tải lại tệp hợp lệ."""
    items = json.loads((root/'configs/model_manifest.json').read_text(encoding='utf-8'))['files']
    missing = []
    for item in items:
        path = root/item['path']
        if not path.is_file() or path.stat().st_size != item['bytes']:
            missing.append(item['path'])
            continue
        h = hashlib.sha256()
        with path.open('rb') as stream:
            for chunk in iter(lambda: stream.read(4*1024*1024), b''):
                h.update(chunk)
        if h.hexdigest() != item['sha256']:
            missing.append(item['path'])
    return missing


def ensure_models(root=ROOT):
    """Tải ZIP khi cần, dùng bộ cài kiểm SHA của từng trọng số rồi xác nhận lại."""
    if not missing_models(root):
        print('Trong so: da du va dung phien ban.', flush=True)
        return
    cfg = json.loads((root/'configs/model_download.json').read_text(encoding='utf-8'))
    if not cfg.get('published', False):
        raise RuntimeError(
            'Goi tai tu dong chua duoc phat hanh. Dung ban day du co san models/ '
            'hoac nap ZIP bang: python tools/prepare_models.py --zip TRONG_SO_UNG_DUNG.zip'
        )
    url = cfg['url']
    if not url.startswith('https://github.com/khoatr094/KLTN-PhanLoaiAmThanh/releases/download/'):
        raise ValueError('Nguon tai khong thuoc ban phat hanh chinh thuc.')
    print('Dang tai trong so lan dau. Vui long giu ket noi Internet.', flush=True)
    with tempfile.TemporaryDirectory(prefix='urban-sound-models-') as folder:
        archive = Path(folder)/'TRONG_SO_UNG_DUNG.zip'
        request = urllib.request.Request(url, headers={'User-Agent': 'UrbanSound-Thesis-App'})
        try:
            with urllib.request.urlopen(request, timeout=60) as response, archive.open('wb') as stream:
                total = 0
                next_notice = 25*1024*1024
                while True:
                    chunk = response.read(1024*1024)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > cfg['max_archive_bytes']:
                        raise ValueError('Goi tai vuot kich thuoc cho phep.')
                    stream.write(chunk)
                    if total >= next_notice:
                        print(f'Da tai {total//(1024*1024)} MB...', flush=True)
                        next_notice += 25*1024*1024
        except (urllib.error.URLError, TimeoutError) as exc:
            raise RuntimeError('Khong tai duoc trong so. Kiem tra Internet hoac dung ban day du co models/.') from exc
        # Import trong hàm để module này chỉ cần thư viện chuẩn khi kiểm tra tệp.
        from tools.prepare_models import install
        if root.resolve() != ROOT.resolve():
            raise ValueError('Chi cai trong thu muc ung dung hien tai.')
        install(archive)
    if missing_models(root):
        raise RuntimeError('Trong so chua hop le sau khi cai. Khong khoi dong mo hinh.')


if __name__ == '__main__':
    sys.path.insert(0, str(ROOT))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Chỉ kiểm tra, không tải')
    args = parser.parse_args()
    if args.check:
        missing = missing_models()
        print('Missing or invalid:', missing)
        raise SystemExit(bool(missing))
    ensure_models()
