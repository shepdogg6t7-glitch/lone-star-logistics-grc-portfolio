<#
.SYNOPSIS
    Deploys Lone Star Logistics Custom SITs and GDPR/CCPA DLP Policies in Microsoft Purview.
.DESCRIPTION
    Connects to Security & Compliance PowerShell, uploads custom-3pl-sits.xml, and provisions
    DLP policies enforcing GDPR Art. 32 and CCPA § 1798.150 controls across M365 workloads.
.NOTES
    Requires ExchangeOnlineManagement module and Compliance Administrator role.
#>

[CmdletBinding()]
param (
    [Parameter(Mandatory = $false)]
    [string]$SitXmlPath = ".\custom-3pl-sits.xml",

    [Parameter(Mandatory = $false)]
    [ValidateSet("TestWithoutNotifications", "TestWithNotifications", "Enable")]
    [string]$PolicyMode = "TestWithNotifications"
)

# 1. Connect to Security & Compliance PowerShell
Write-Host "[*] Connecting to Microsoft Purview Security & Compliance PowerShell..." -ForegroundColor Cyan
Connect-IPPSSession -ErrorAction Stop

# 2. Import Custom 3PL Sensitive Information Type Rule Package
if (Test-Path $SitXmlPath) {
    Write-Host "[*] Importing custom 3PL SIT rule package from $SitXmlPath..." -ForegroundColor Cyan
    $xmlBytes = [System.IO.File]::ReadAllBytes((Resolve-Path $SitXmlPath))
    New-DlpSensitiveInformationTypeRulePackage -FileData $xmlBytes -ErrorAction Stop
    Write-Host "[+] Custom SIT package imported successfully." -ForegroundColor Green
} else {
    Write-Error "SIT XML file not found at $SitXmlPath"
    exit 1
}

# 3. Create GDPR Cross-Border & EU PII Protection Policy (DLP-GDPR-01)
$gdprPolicyName = "3PL-GDPR-EU-Data-Protection"
Write-Host "[*] Creating DLP Policy: $gdprPolicyName (Mode: $PolicyMode)..." -ForegroundColor Cyan

New-DlpCompliancePolicy -Name $gdprPolicyName `
    -Comment "Enforces GDPR Art. 5(1)(f) and Art. 32 controls against unauthorized external sharing of EU personal data." `
    -ExchangeLocation All `
    -SharePointLocation All `
    -OneDriveLocation All `
    -TeamsLocation All `
    -Mode $PolicyMode

$gdprSensitiveTypes = @(
    @{Name = "EU Debit Card Number"; minCount = "1"},
    @{Name = "International Banking Account Number (IBAN)"; minCount = "1"},
    @{Name = "EU Passport Number"; minCount = "1"}
)

New-DlpComplianceRule -Name "DLP-GDPR-01-Block-External-EU-PII" `
    -Policy $gdprPolicyName `
    -ContentContainsSensitiveInformation $gdprSensitiveTypes `
    -AccessScope NotInOrganization `
    -BlockAccess $true `
    -BlockAccessScope All `
    -AllowOverride WithJustification `
    -NotifyUser TypePrimary `
    -NotifyPolicyTipCustomDialog "POLICY ALERT (GDPR Art. 32): External sharing of EU personal or banking data is restricted. Provide a business justification or use encrypted partner transfer."

# 4. Create CCPA California Resident & Driver PII Policy (DLP-CCPA-01)
$ccpaPolicyName = "3PL-CCPA-Driver-Consumer-PI"
Write-Host "[*] Creating DLP Policy: $ccpaPolicyName (Mode: $PolicyMode)..." -ForegroundColor Cyan

New-DlpCompliancePolicy -Name $ccpaPolicyName `
    -Comment "Enforces CCPA § 1798.150 duty to protect California resident PI and 3PL driver CDL/SSN records." `
    -ExchangeLocation All `
    -SharePointLocation All `
    -OneDriveLocation All `
    -TeamsLocation All `
    -EndpointDlpLocation All `
    -Mode $PolicyMode

$ccpaSensitiveTypes = @(
    @{Name = "U.S. Social Security Number (SSN)"; minCount = "1"},
    @{Name = "California Driver's License Number"; minCount = "1"},
    @{Name = "3PL-Driver-CDL-Profile"; minCount = "1"}
)

New-DlpComplianceRule -Name "DLP-CCPA-01-HardBlock-Driver-PII" `
    -Policy $ccpaPolicyName `
    -ContentContainsSensitiveInformation $ccpaSensitiveTypes `
    -AccessScope NotInOrganization `
    -BlockAccess $true `
    -BlockAccessScope All `
    -GenerateAlert "grc-compliance@lonestarlogistics.example" `
    -NotifyUser TypePrimary `
    -NotifyPolicyTipCustomDialog "BLOCKED (CCPA § 1798.150): Driver CDL, SSN, or California resident PI cannot be transmitted externally or copied to removable media."

Write-Host "[+] Purview DLP provisioning complete. Verify policy status in the Purview Compliance Portal." -ForegroundColor Green
