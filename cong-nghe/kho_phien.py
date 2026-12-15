"""Bài B · Kho che dữ liệu theo phiên, mở lại được (TODO T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import re
import sys
from itertools import count
from threading import Lock

from quet_pii import quet

MAU_THE = re.compile(r"<[A-Z_]+_[0-9]+>")


class KhoPhien:
    def __init__(self) -> None:
        self._the_theo_gia_tri: dict[str, dict[str, str]] = {}
        self._gia_tri_theo_the: dict[str, dict[str, str]] = {}
        # Cấp số trên toàn kho và không tua lại sau khi đóng phiên.
        self._so_the = count(1)
        self._khoa = Lock()

    def che(self, phien: str, van_ban: str) -> str:
        """Che dữ liệu bằng thẻ riêng của phiên, giữ nguyên giá trị để mở lại."""
        loai_theo_gia_tri = {gia_tri: loai for loai, gia_tri in quet(van_ban)}
        # Bảo toàn cả chuỗi trông giống thẻ mà người dùng đã tự gõ.
        for the in MAU_THE.findall(van_ban):
            loai_theo_gia_tri.setdefault(the, "THE")
        if not loai_theo_gia_tri:
            return van_ban
        gia_tri_dai_truoc = sorted(loai_theo_gia_tri, key=len, reverse=True)
        mau = re.compile("|".join(map(re.escape, gia_tri_dai_truoc)))
        with self._khoa:
            xuoi = self._the_theo_gia_tri.setdefault(phien, {})
            nguoc = self._gia_tri_theo_the.setdefault(phien, {})

            def thay(khop: re.Match[str]) -> str:
                gia_tri = khop.group()
                if gia_tri not in xuoi:
                    the = f"<{loai_theo_gia_tri[gia_tri]}_{next(self._so_the)}>"
                    xuoi[gia_tri] = the
                    nguoc[the] = gia_tri
                return xuoi[gia_tri]

            return mau.sub(thay, van_ban)

    def mo(self, phien: str, van_ban: str) -> str:
        """Mở đúng một lớp thẻ, chỉ dùng ánh xạ của phiên hiện tại."""
        with self._khoa:
            nguoc = self._gia_tri_theo_the.get(phien, {})
            return MAU_THE.sub(lambda m: nguoc.get(m.group(), m.group()), van_ban)

    def dong(self, phien: str) -> None:
        """Xóa hai chiều ánh xạ khi khách đăng xuất hoặc hết phiên."""
        with self._khoa:
            self._the_theo_gia_tri.pop(phien, None)
            self._gia_tri_theo_the.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
