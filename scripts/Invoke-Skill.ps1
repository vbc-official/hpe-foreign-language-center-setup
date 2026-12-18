<#
.SYNOPSIS
PowerShell runner for standalone skill repository hpe-foreign-language-center-setup.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hpe-foreign-language-center-setup'
)

$ErrorActionPreference = 'Stop'
$SkillId = '361'
$SkillSlug = 'hpe-foreign-language-center-setup'
$RepoUrl = 'https://github.com/vbc-official/hpe-foreign-language-center-setup.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin pháp nhân chủ đầu tư'; Detail = 'Giấy ĐKKD của doanh nghiệp có mã ngành giáo dục phù hợp (8559 - Giáo dục khác chưa được phân vào đâu).' },
    @{ Field = 'Hồ sơ Giám đốc trung tâm'; Detail = 'Bằng tốt nghiệp đại học chuyên ngành ngoại ngữ/tin học (hoặc đại học + chứng chỉ ngoại ngữ bậc 3 trở lên), lý lịch tư pháp, kinh nghiệm quản lý giáo dục.' },
    @{ Field = 'Hồ sơ mặt bằng & PCCC'; Detail = 'Hợp đồng thuê địa điểm (thời hạn tối thiểu theo quy định), bản vẽ các phòng học (đảm bảo diện tích/học viên) và Văn bản nghiệm thu/kiểm tra an toàn PCCC.' },
    @{ Field = 'Đội ngũ giáo viên & Giáo trình'; Detail = 'Bằng cấp sư phạm/chứng chỉ nghiệp vụ sư phạm của giáo viên Việt Nam, Giấy phép lao động & chứng chỉ giảng dạy (TESOL/CELTA) của giáo viên nước ngoài, bộ giáo trình dự kiến.' }
)
$Checklist = @(
    'Đề án thành lập Trung tâm ngoại ngữ/tin học/kỹ năng sống chuẩn cấu trúc Sở GD&ĐT.',
    'Bộ hồ sơ Bước 1 (Xin thành lập) và Bước 2 (Xin phép hoạt động giáo dục) theo Nghị định 125/2024/NĐ-CP.',
    'Bảng kiểm tra điều kiện bằng cấp Giám đốc, giáo viên Việt Nam/nước ngoài và cơ sở vật chất - PCCC.',
    'Khung chương trình đào tạo chi tiết và Nội quy hoạt động của trung tâm.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thủ tục thành lập Trung tâm ngoại ngữ, tin học và kỹ năng sống'
            Category = 'Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
