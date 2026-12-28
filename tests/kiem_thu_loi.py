"""Kiem tra dieu kien hoan thanh cac checkpoint CP1-CP4."""

import ast
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class KiemThuCheckpoint(unittest.TestCase):
    def doc_tep(self, relative_path, checkpoint, huong_dan):
        path = ROOT / relative_path
        self.assertTrue(
            path.is_file(),
            f"{checkpoint}: Chua co {relative_path}. {huong_dan}",
        )
        content = path.read_text(encoding="utf-8")
        self.assertTrue(
            content.strip(),
            f"{checkpoint}: {relative_path} dang rong. {huong_dan}",
        )
        return content

    def assert_co_noi_dung(self, content, required_terms, checkpoint, file_path):
        normalized = content.casefold()
        missing = [term for term in required_terms if term.casefold() not in normalized]
        self.assertFalse(
            missing,
            f"{checkpoint}: Bo sung {missing} trong {file_path}.",
        )

    def test_cp1_tai_lieu_giam_thieu_loi(self):
        path = "docs/cac-phuong-phap-giam-thieu-loi.md"
        content = self.doc_tep(
            path,
            "CP1",
            "Viet tai lieu ve cac phuong phap trong checkpoint.md, muc 4 - Giai doan 1.",
        )
        self.assert_co_noi_dung(
            content,
            ["phân tích", "thiết kế", "kiểm thử", "rà soát", "xử lý ngoại lệ", "ghi nhật ký"],
            "CP1",
            path,
        )

    def test_cp1_tai_lieu_go_loi_va_phan_loai_loi(self):
        path = "docs/ky-thuat-go-loi.md"
        content = self.doc_tep(
            path,
            "CP1",
            "Viet tai lieu ky thuat va cac loai loi tai file nay.",
        )
        self.assert_co_noi_dung(
            content,
            ["gỡ lỗi", "lỗi cú pháp", "lỗi khi thực thi", "lỗi logic", "đầu vào"],
            "CP1",
            path,
        )

    def test_cp1_co_tai_lieu_tham_khao(self):
        path = "docs/cac-phuong-phap-giam-thieu-loi.md"
        content = self.doc_tep(
            path,
            "CP1",
            "Them muc tai lieu tham khao vao cuoi tai lieu.",
        )
        self.assertRegex(
            content.casefold(),
            r"tài liệu tham khảo|references",
            f"CP1: Them muc tai lieu tham khao tai {path}.",
        )

    def test_cp2_ma_nguon_ton_tai_va_cu_phap_python_hop_le(self):
        for relative_path in ("src/ung_dung.py", "src/vi_du_loi.py"):
            source = self.doc_tep(
                relative_path,
                "CP2",
                "Hoan thien ung dung va cac vi du loi trong file nay.",
            )
            try:
                ast.parse(source, filename=relative_path)
            except SyntaxError as error:
                self.fail(
                    f"CP2: Loi cu phap Python tai {relative_path}, dong "
                    f"{error.lineno}. Hay sua file nay truoc khi chay ung dung."
                )

    def test_cp3_khai_bao_rollbar_trong_requirements(self):
        path = "requirements.txt"
        content = self.doc_tep(
            path,
            "CP3",
            "Khai bao thu vien Rollbar trong requirements.txt.",
        )
        dependencies = [
            line.strip().split("#", 1)[0].strip()
            for line in content.splitlines()
            if line.strip() and not line.lstrip().startswith("#")
        ]
        self.assertTrue(
            any(re.match(r"rollbar(?:\s|[<>=!~;\[]|$)", line, re.IGNORECASE) for line in dependencies),
            f"CP3: Them dependency rollbar vao {path}.",
        )

    def test_cp3_rollbar_duoc_khoi_tao_tu_bien_moi_truong(self):
        source_files = (ROOT / "src").glob("*.py")
        sources = {
            path.relative_to(ROOT).as_posix(): path.read_text(encoding="utf-8")
            for path in source_files
        }
        self.assertTrue(
            sources,
            "CP3: Chua co ma Python trong src/. Can cap nhat src/ung_dung.py.",
        )
        combined = "\n".join(sources.values()).casefold()
        self.assertIn(
            "rollbar.init",
            combined,
            "CP3: Khoi tao Rollbar trong src/ung_dung.py hoac tep cau hinh trong src/.",
        )
        self.assertIn(
            "rollbar_access_token",
            combined,
            "CP3: Doc ROLLBAR_ACCESS_TOKEN tu bien moi truong trong src/ung_dung.py "
            "hoac tep cau hinh trong src/.",
        )

    def test_cp3_co_mau_bien_moi_truong_va_gitignore(self):
        example_path = ".env.example"
        example = self.doc_tep(
            example_path,
            "CP3",
            "Tao .env.example chi chua ten bien, khong chua token that.",
        )
        self.assertIn(
            "ROLLBAR_ACCESS_TOKEN",
            example,
            f"CP3: Khai bao ten bien ROLLBAR_ACCESS_TOKEN trong {example_path}.",
        )

        gitignore_path = ".gitignore"
        gitignore = self.doc_tep(
            gitignore_path,
            "CP3",
            "Tao .gitignore va bo qua tep .env.",
        )
        ignored_entries = {
            line.strip().lstrip("/")
            for line in gitignore.splitlines()
            if line.strip() and not line.lstrip().startswith("#")
        }
        self.assertTrue(
            ".env" in ignored_entries,
            f"CP3: Them chinh xac .env vao {gitignore_path} de khong bo qua .env.example.",
        )

    def test_cp3_khong_co_rollbar_token_that_trong_ma_nguon_va_mau(self):
        files = list((ROOT / "src").glob("*.py"))
        example = ROOT / ".env.example"
        if example.is_file():
            files.append(example)
        token_pattern = re.compile(
            r"\bpost_(?:server|client)_item[./_-][A-Za-z0-9_./-]{20,}",
            re.IGNORECASE,
        )
        leaked_files = [
            path.relative_to(ROOT).as_posix()
            for path in files
            if token_pattern.search(path.read_text(encoding="utf-8"))
        ]
        self.assertFalse(
            leaked_files,
            "CP3: Phat hien chuoi giong Rollbar access token trong "
            + ", ".join(leaked_files)
            + ". Xoa token va thu hoi token neu da tung commit.",
        )

    def test_cp4_readme_huong_dan_chay_bo_kiem_thu(self):
        path = "README.md"
        readme = self.doc_tep(path, "CP4", "Them huong dan chay kiem thu vao README.md.")
        command = 'python3 -m unittest discover -s tests -p "kiem_thu_loi.py"'
        self.assertIn(
            command,
            readme,
            f"CP4: Them lenh `{command}` vao {path}.",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)