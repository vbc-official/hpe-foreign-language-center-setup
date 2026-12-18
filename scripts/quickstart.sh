#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="361"
SKILL_SLUG="hpe-foreign-language-center-setup"
REPO_URL="https://github.com/vbc-official/hpe-foreign-language-center-setup.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin pháp nhân chủ đầu tư" "Giấy ĐKKD của doanh nghiệp có mã ngành giáo dục phù hợp (8559 - Giáo dục khác chưa được phân vào đâu)."
  printf '  - %s: %s\n' "Hồ sơ Giám đốc trung tâm" "Bằng tốt nghiệp đại học chuyên ngành ngoại ngữ/tin học (hoặc đại học + chứng chỉ ngoại ngữ bậc 3 trở lên), lý lịch tư pháp, kinh nghiệm quản lý giáo dục."
  printf '  - %s: %s\n' "Hồ sơ mặt bằng & PCCC" "Hợp đồng thuê địa điểm (thời hạn tối thiểu theo quy định), bản vẽ các phòng học (đảm bảo diện tích/học viên) và Văn bản nghiệm thu/kiểm tra an toàn PCCC."
  printf '  - %s: %s\n' "Đội ngũ giáo viên & Giáo trình" "Bằng cấp sư phạm/chứng chỉ nghiệp vụ sư phạm của giáo viên Việt Nam, Giấy phép lao động & chứng chỉ giảng dạy (TESOL/CELTA) của giáo viên nước ngoài, bộ giáo trình dự kiến."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Đề án thành lập Trung tâm ngoại ngữ/tin học/kỹ năng sống chuẩn cấu trúc Sở GD&ĐT."
  printf '%s\n' "2. [ ] Bộ hồ sơ Bước 1 (Xin thành lập) và Bước 2 (Xin phép hoạt động giáo dục) theo Nghị định 125/2024/NĐ-CP."
  printf '%s\n' "3. [ ] Bảng kiểm tra điều kiện bằng cấp Giám đốc, giáo viên Việt Nam/nước ngoài và cơ sở vật chất - PCCC."
  printf '%s\n' "4. [ ] Khung chương trình đào tạo chi tiết và Nội quy hoạt động của trung tâm."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
