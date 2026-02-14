#!/usr/bin/env python3
"""
GitHub 마크다운을 Word DOCX로 변환하는 스크립트

사용법:
    python convert_md_to_docx.py <github_url> [output_path]

예제:
    python convert_md_to_docx.py https://github.com/user/repo/blob/main/README.md
    python convert_md_to_docx.py https://github.com/user/repo/blob/main/README.md ./output/
"""

import sys
import os
import subprocess
import urllib.request
import urllib.error
from pathlib import Path
import tempfile
import re


def convert_github_url_to_raw(url):
    """
    일반 GitHub URL을 raw URL로 변환

    예:
        https://github.com/user/repo/blob/main/README.md
        -> https://raw.githubusercontent.com/user/repo/main/README.md
    """
    # 이미 raw URL인 경우
    if 'raw.githubusercontent.com' in url:
        return url

    # github.com URL 패턴 매칭
    pattern = r'https://github\.com/([^/]+)/([^/]+)/blob/(.+)'
    match = re.match(pattern, url)

    if match:
        user, repo, path = match.groups()
        raw_url = f'https://raw.githubusercontent.com/{user}/{repo}/{path}'
        return raw_url

    # 매칭 실패 시 원본 URL 반환
    return url


def download_markdown(url):
    """
    URL에서 마크다운 콘텐츠 다운로드

    Returns:
        tuple: (content, filename)
    """
    try:
        # raw URL로 변환
        raw_url = convert_github_url_to_raw(url)
        print(f"다운로드 중: {raw_url}")

        # 마크다운 다운로드
        with urllib.request.urlopen(raw_url) as response:
            content = response.read().decode('utf-8')

        # 파일명 추출
        filename = raw_url.split('/')[-1]
        if not filename.endswith('.md'):
            filename = 'document.md'

        return content, filename

    except urllib.error.HTTPError as e:
        print(f"❌ HTTP 에러: {e.code} - {e.reason}")
        print(f"URL: {raw_url}")
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"❌ URL 에러: {e.reason}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 다운로드 중 오류 발생: {e}")
        sys.exit(1)


def check_pandoc():
    """
    Pandoc이 설치되어 있는지 확인
    """
    try:
        result = subprocess.run(
            ['pandoc', '--version'],
            capture_output=True,
            text=True,
            check=True
        )
        version_line = result.stdout.split('\n')[0]
        print(f"✓ Pandoc 감지: {version_line}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Pandoc이 설치되어 있지 않습니다.")
        print("\n설치 방법:")
        print("  Windows: choco install pandoc")
        print("  macOS:   brew install pandoc")
        print("  Linux:   sudo apt-get install pandoc")
        print("\n공식 사이트: https://pandoc.org/installing.html")
        return False


def convert_to_docx(md_content, md_filename, output_path=None):
    """
    마크다운을 DOCX로 변환

    Args:
        md_content: 마크다운 문자열
        md_filename: 원본 파일명
        output_path: 출력 경로 (선택사항)

    Returns:
        str: 생성된 DOCX 파일 경로
    """
    # 임시 마크다운 파일 생성
    with tempfile.NamedTemporaryFile(
        mode='w',
        suffix='.md',
        delete=False,
        encoding='utf-8'
    ) as temp_md:
        temp_md.write(md_content)
        temp_md_path = temp_md.name

    try:
        # 출력 파일명 결정
        docx_filename = md_filename.replace('.md', '.docx')

        if output_path:
            # 출력 경로가 디렉토리인 경우
            output_dir = Path(output_path)
            if not output_dir.exists():
                output_dir.mkdir(parents=True, exist_ok=True)
            docx_path = output_dir / docx_filename
        else:
            # 현재 디렉토리에 저장
            docx_path = Path.cwd() / docx_filename

        # Pandoc 변환 실행
        print(f"\n변환 중: {md_filename} -> {docx_filename}")

        result = subprocess.run(
            ['pandoc', temp_md_path, '-o', str(docx_path)],
            capture_output=True,
            text=True,
            check=True
        )

        print(f"✓ 변환 완료!")
        print(f"✓ 저장 위치: {docx_path.absolute()}")

        return str(docx_path)

    except subprocess.CalledProcessError as e:
        print(f"❌ Pandoc 변환 실패:")
        print(e.stderr)
        sys.exit(1)

    finally:
        # 임시 파일 삭제
        try:
            os.unlink(temp_md_path)
        except:
            pass


def main():
    """
    메인 함수
    """
    # 인자 확인
    if len(sys.argv) < 2:
        print("사용법: python convert_md_to_docx.py <github_url> [output_path]")
        print("\n예제:")
        print("  python convert_md_to_docx.py https://github.com/user/repo/blob/main/README.md")
        print("  python convert_md_to_docx.py https://github.com/user/repo/blob/main/README.md ./output/")
        sys.exit(1)

    github_url = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None

    print("=" * 60)
    print("GitHub 마크다운 → Word DOCX 변환기")
    print("=" * 60)

    # Pandoc 확인
    if not check_pandoc():
        sys.exit(1)

    # 마크다운 다운로드
    md_content, md_filename = download_markdown(github_url)
    print(f"✓ 다운로드 완료: {md_filename} ({len(md_content)} bytes)")

    # DOCX로 변환
    docx_path = convert_to_docx(md_content, md_filename, output_path)

    print("\n" + "=" * 60)
    print("✓ 모든 작업이 완료되었습니다!")
    print("=" * 60)
    print(f"\n생성된 파일: {docx_path}")


if __name__ == '__main__':
    main()
