#!/usr/bin/env python3
"""Python runner and input validator for hpe-foreign-language-center-setup."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "361",
  "slug": "hpe-foreign-language-center-setup",
  "title": "Thủ tục thành lập Trung tâm ngoại ngữ, tin học và kỹ năng sống",
  "description": "Hướng dẫn trọn bộ thủ tục xin Quyết định thành lập và Quyết định cho phép hoạt động giáo dục đối với Trung tâm ngoại ngữ, tin học hoặc kỹ năng sống theo quy định mới nhất của Bộ GD&ĐT.",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin pháp nhân chủ đầu tư",
      "detail": "Giấy ĐKKD của doanh nghiệp có mã ngành giáo dục phù hợp (8559 - Giáo dục khác chưa được phân vào đâu)."
    },
    {
      "field": "Hồ sơ Giám đốc trung tâm",
      "detail": "Bằng tốt nghiệp đại học chuyên ngành ngoại ngữ/tin học (hoặc đại học + chứng chỉ ngoại ngữ bậc 3 trở lên), lý lịch tư pháp, kinh nghiệm quản lý giáo dục."
    },
    {
      "field": "Hồ sơ mặt bằng & PCCC",
      "detail": "Hợp đồng thuê địa điểm (thời hạn tối thiểu theo quy định), bản vẽ các phòng học (đảm bảo diện tích/học viên) và Văn bản nghiệm thu/kiểm tra an toàn PCCC."
    },
    {
      "field": "Đội ngũ giáo viên & Giáo trình",
      "detail": "Bằng cấp sư phạm/chứng chỉ nghiệp vụ sư phạm của giáo viên Việt Nam, Giấy phép lao động & chứng chỉ giảng dạy (TESOL/CELTA) của giáo viên nước ngoài, bộ giáo trình dự kiến."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện mặt bằng, PCCC và nhân sự Giám đốc",
      "actions": [
        "Xác minh địa điểm thuê có đủ phòng học, phòng chức năng, ánh sáng, vệ sinh và đáp ứng quy định an toàn PCCC theo quy mô tầng/diện tích.",
        "Kiểm tra hồ sơ Giám đốc trung tâm: đủ tiêu chuẩn trình độ chuyên môn, thâm niên công tác trong ngành giáo dục và không thuộc đối tượng bị cấm."
      ]
    },
    {
      "stepTitle": "Bước 1 - Lập hồ sơ đề nghị Thành lập trung tâm",
      "actions": [
        "Soạn Tờ trình đề nghị thành lập trung tâm và Đề án thành lập trung tâm (mục tiêu, sứ mệnh, cơ cấu tổ chức, lộ trình tài chính, cơ sở vật chất).",
        "Nộp hồ sơ tại Sở Giáo dục và Đào tạo (qua Cổng dịch vụ công hoặc Trung tâm hành chính công) để nhận Quyết định thành lập trung tâm."
      ]
    },
    {
      "stepTitle": "Chuẩn bị giáo trình, đội ngũ giáo viên và cơ sở vật chất thực tế",
      "actions": [
        "Hoàn thiện khung chương trình đào tạo chi tiết từng khóa học, tài liệu giảng dạy (đảm bảo nguồn gốc hợp pháp, không vi phạm bản quyền hoặc chủ quyền lãnh thổ).",
        "Ký hợp đồng lao động/thỉnh giảng với giáo viên đạt chuẩn; hoàn tất mua sắm bàn ghế, bảng, thiết bị nghe nhìn/máy tính và treo nội quy phòng cháy."
      ]
    },
    {
      "stepTitle": "Bước 2 - Lập hồ sơ đề nghị Cho phép hoạt động giáo dục",
      "actions": [
        "Chuẩn bị Tờ trình đề nghị cho phép hoạt động giáo dục kèm danh sách trích ngang Giám đốc, giáo viên, văn bản chứng minh quyền sử dụng đất/thuê nhà, hồ sơ PCCC và danh mục giáo trình.",
        "Nộp hồ sơ lên Sở GD&ĐT và tiếp đoàn thẩm định thực tế xuống kiểm tra phòng học, hồ sơ nhân sự, thiết bị giảng dạy."
      ]
    },
    {
      "stepTitle": "Công bố công khai và thực hiện chế độ báo cáo định kỳ",
      "actions": [
        "Sau khi nhận Quyết định cho phép hoạt động giáo dục, thực hiện công khai thông tin trung tâm, học phí và chương trình đào tạo trên website/bảng tin.",
        "Lưu ý chỉ được tuyển sinh và giảng dạy các chương trình đã đăng ký; thực hiện báo cáo định kỳ 6 tháng/1 năm cho Sở GD&ĐT."
      ]
    }
  ],
  "rules": [
    "Quy trình 2 bước bắt buộc: Bước 1 (Quyết định thành lập) -> Bước 2 (Quyết định cho phép hoạt động giáo dục). Tuyệt đối không được tuyển sinh khi mới có Quyết định ở Bước 1.",
    "Tiêu chuẩn diện tích phòng học tối thiểu: Thông thường >= 1.5 m2/học viên (kiểm tra quy định cụ thể tại Nghị định 125/2024/NĐ-CP và quy chuẩn địa phương).",
    "Giáo viên nước ngoài giảng dạy ngoại ngữ phải có Giấy phép lao động đúng vị trí tại trung tâm, bằng đại học và chứng chỉ giảng dạy ngoại ngữ (TESOL, TEFL, CELTA...)."
  ],
  "pitfalls": [
    "Ký hợp đồng thuê nhà xong mới phát hiện tòa nhà không đủ điều kiện nghiệm thu PCCC hoặc không có lối thoát hiểm thứ 2 theo quy chuẩn giáo dục.",
    "Tuyển sinh và khai giảng lớp học ngay khi mới nhận Giấy ĐKKD của công ty mà chưa xin Quyết định cho phép hoạt động giáo dục của Sở GD&ĐT.",
    "Sử dụng giáo viên nước ngoài đi dạy bằng visa du lịch hoặc dùng giáo trình photo lậu, bản đồ sai lệch."
  ],
  "checklist": [
    "Đề án thành lập Trung tâm ngoại ngữ/tin học/kỹ năng sống chuẩn cấu trúc Sở GD&ĐT.",
    "Bộ hồ sơ Bước 1 (Xin thành lập) và Bước 2 (Xin phép hoạt động giáo dục) theo Nghị định 125/2024/NĐ-CP.",
    "Bảng kiểm tra điều kiện bằng cấp Giám đốc, giáo viên Việt Nam/nước ngoài và cơ sở vật chất - PCCC.",
    "Khung chương trình đào tạo chi tiết và Nội quy hoạt động của trung tâm."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
