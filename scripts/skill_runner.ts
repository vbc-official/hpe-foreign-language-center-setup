import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
