# Aurora Dynamics — IT and Information Security Policy

> **Fictional company notice.** Aurora Dynamics Pvt. Ltd. does not exist in the
> market. Every name, employee ID, salary and figure here is synthetic and
> generated for an Agentic RAG demonstration. Do not treat it as real data.

## 1. Purpose and Scope

This policy defines the security rules that protect Aurora Dynamics systems and
customer data. It applies to all employees, contractors and interns, on all
company and personal devices used for work.

## 2. Policy Sections

### 2.1 Account and Password Policy

Passwords must be at least 14 characters long, must not be reused across systems, and must be rotated every 180 days. A corporate password manager is mandatory.

- Minimum length of 14 characters
- No reuse across company or personal accounts
- Rotation every 180 days
- Password manager use is mandatory

### 2.2 Multi-Factor Authentication

MFA is mandatory for all company accounts including email, VPN, code repositories and cloud consoles. Authenticator apps or hardware keys are preferred over SMS.

- MFA on all company accounts
- Hardware key for admins
- Lost device reported within 24 hours
- SMS avoided where possible

### 2.3 Device and Endpoint Security

All laptops must be full-disk encrypted, run approved EDR software, and lock automatically after five minutes of inactivity.

- Full-disk encryption
- EDR installed and current
- MDM enrolment for personal devices
- Five-minute auto-lock
- USB mass-storage blocked by default

### 2.4 Network and VPN

Company systems must be accessed over the corporate VPN when outside an office. Public Wi-Fi must never be used without the VPN.

- VPN for off-site access
- No public Wi-Fi without VPN
- Guest network isolated
- No personal routers on the corporate network

### 2.5 Data Classification

Data is classified as Public, Internal, Confidential or Restricted. Employee salary, payroll and HR records are Confidential and restricted to People and Finance teams.

- Public: marketing material
- Internal: policies and notices
- Confidential: employee and contract data
- Restricted: customer data and credentials

### 2.6 Email and Phishing

Suspicious email must be reported to the security team and never clicked. Quarterly simulated phishing tests measure awareness.

- Report suspicious mail
- Do not click unknown links
- Quarterly phishing simulations
- No opening unknown attachments

### 2.7 Incident Reporting

Any suspected incident must be reported within one hour. Confirmed breaches are escalated to the Head of Information Security and CEO within four hours.

- Report within one hour
- No self-investigation
- Escalate breach within four hours
- Notify customers per contract

### 2.8 Access Reviews and Offboarding

Access rights are reviewed every six months. On exit, all accounts are disabled within four hours of the last working day.

- Half-yearly access review
- Accounts disabled within four hours
- Devices returned on or before last day
- Least-privilege enforced

## 3. System Inventory

| System ID | System | Domain | Owner | Classification | MFA | SSO | Review |
|---|---|---|---|---|---|---|---|
| SYS-500 | Okta SSO | Analytics | Varun Mukherjee | Confidential | Yes | Yes | Quarterly |
| SYS-501 | GitHub Enterprise | Infrastructure | Nisha Banerjee | Confidential | Yes | Yes | Half-yearly |
| SYS-502 | Jenkins CI | Analytics | Abhishek Qureshi | Restricted | Yes | Yes | Annual |
| SYS-503 | Jira | Core Banking | Varun Mukherjee | Restricted | Yes | Yes | Quarterly |
| SYS-504 | Confluence | Engineering | Varun Patel | Restricted | No | Yes | Annual |
| SYS-505 | Datadog | Infrastructure | Dev Patel | Restricted | Yes | Yes | Half-yearly |
| SYS-506 | Snowflake | Analytics | Tanmay Bhat | Restricted | Yes | No | Half-yearly |
| SYS-507 | dbt Cloud | HR | Vivek Raghavan | Internal | Yes | Yes | Quarterly |
| SYS-508 | Airflow | Engineering | Lakshmi Mehta | Restricted | Yes | No | Quarterly |
| SYS-509 | Salesforce | Finance | Lakshmi Das | Restricted | Yes | Yes | Quarterly |
| SYS-510 | Zendesk | HR | Bhavna Singh | Confidential | Yes | Yes | Half-yearly |
| SYS-511 | NetSuite | HR | Varun Patel | Confidential | No | Yes | Half-yearly |
| SYS-512 | Gusto Payroll | Finance | Arjun Deshpande | Internal | Yes | Yes | Annual |
| SYS-513 | Workday | Security | Tanmay Bhat | Internal | No | Yes | Half-yearly |
| SYS-514 | Greenhouse | Finance | Vikram Rao | Internal | Yes | Yes | Half-yearly |
| SYS-515 | Slack | Analytics | Nisha Banerjee | Internal | Yes | Yes | Quarterly |
| SYS-516 | Zoom | HR | Rohit Sharma | Confidential | Yes | Yes | Quarterly |
| SYS-517 | Google Workspace | Infrastructure | Abhishek Qureshi | Confidential | Yes | Yes | Annual |
| SYS-518 | AWS Console | Engineering | Tanmay Bhat | Internal | Yes | No | Quarterly |
| SYS-519 | Azure Portal | HR | Sandeep Menon | Restricted | Yes | Yes | Half-yearly |
| SYS-520 | Cloudflare | Identity | Sanya Trivedi | Confidential | Yes | Yes | Annual |
| SYS-521 | Vault | Core Banking | Abhishek Qureshi | Confidential | Yes | Yes | Half-yearly |
| SYS-522 | PagerDuty | Analytics | Nisha Banerjee | Internal | Yes | Yes | Half-yearly |
| SYS-523 | Grafana | Support | Sandeep Menon | Confidential | Yes | Yes | Quarterly |
| SYS-524 | Prometheus | Analytics | Nisha Banerjee | Restricted | No | Yes | Half-yearly |
| SYS-525 | Kubernetes Prod | Engineering | Payal Das | Restricted | Yes | Yes | Annual |
| SYS-526 | Kubernetes Staging | Engineering | Payal Das | Restricted | Yes | Yes | Quarterly |
| SYS-527 | Postgres Prod | Security | Payal Das | Confidential | Yes | No | Annual |
| SYS-528 | Redis Cache | Identity | Ananya Iyer | Restricted | Yes | Yes | Half-yearly |
| SYS-529 | Kafka Cluster | Identity | Bhavna Singh | Restricted | Yes | No | Annual |
| SYS-530 | S3 Data Lake | Marketing | Amit Reddy | Internal | Yes | Yes | Annual |
| SYS-531 | MLflow | Marketing | Dev Patel | Confidential | Yes | Yes | Half-yearly |
| SYS-532 | SageMaker | Finance | Rohit Sharma | Internal | Yes | Yes | Half-yearly |
| SYS-533 | Looker | HR | Kavita Naidu | Restricted | Yes | Yes | Half-yearly |
| SYS-534 | Tableau | Engineering | Bhavna Kaur | Restricted | Yes | Yes | Half-yearly |
| SYS-535 | Figma | Marketing | Aarav Kulkarni | Internal | Yes | No | Quarterly |
| SYS-536 | Miro | Support | Gaurav Naidu | Internal | Yes | Yes | Annual |
| SYS-537 | Notion | Core Banking | Dev Patel | Internal | Yes | Yes | Annual |
| SYS-538 | DocuSign | Support | Aarav Kulkarni | Internal | Yes | Yes | Half-yearly |
| SYS-539 | Concur Expenses | Infrastructure | Rahul Gupta | Confidential | Yes | Yes | Annual |
| SYS-540 | Okta Verify | Infrastructure | Kavita Naidu | Internal | Yes | Yes | Annual |
| SYS-541 | Duo MFA | Security | Amit Reddy | Internal | Yes | No | Quarterly |
| SYS-542 | CrowdStrike EDR | HR | Gaurav Naidu | Confidential | Yes | Yes | Annual |
| SYS-543 | Nessus Scanner | Engineering | Varun Mukherjee | Confidential | Yes | No | Half-yearly |
| SYS-544 | Splunk SIEM | Marketing | Kavita Naidu | Internal | Yes | Yes | Half-yearly |
| SYS-545 | Wiz CSPM | Infrastructure | Lakshmi Das | Restricted | Yes | Yes | Half-yearly |
| SYS-546 | Tenable | Analytics | Abhishek Qureshi | Restricted | Yes | Yes | Annual |
| SYS-547 | Aqua Security | Security | Vivek Singh | Internal | No | Yes | Quarterly |
| SYS-548 | Snyk | Engineering | Ananya Iyer | Internal | No | Yes | Half-yearly |
| SYS-549 | GitHub Actions | HR | Rohit Sharma | Internal | Yes | Yes | Annual |
| SYS-550 | Okta SSO #1 | Identity | Nisha Banerjee | Internal | Yes | Yes | Annual |
| SYS-551 | GitHub Enterprise #2 | Analytics | Dev Patel | Internal | Yes | Yes | Half-yearly |
| SYS-552 | Jenkins CI #3 | Analytics | Bhavna Singh | Confidential | Yes | Yes | Annual |
| SYS-553 | Jira #4 | Identity | Sanya Trivedi | Restricted | Yes | Yes | Half-yearly |
| SYS-554 | Confluence #5 | Infrastructure | Vikram Rao | Confidential | Yes | No | Half-yearly |
| SYS-555 | Datadog #6 | Finance | Bhavna Kaur | Restricted | Yes | No | Annual |
| SYS-556 | Snowflake #7 | Support | Sanya Trivedi | Restricted | Yes | Yes | Annual |
| SYS-557 | dbt Cloud #8 | Analytics | Nisha Banerjee | Restricted | Yes | Yes | Half-yearly |
| SYS-558 | Airflow #9 | Core Banking | Payal Das | Restricted | Yes | Yes | Annual |
| SYS-559 | Salesforce #10 | Engineering | Tanmay Bhat | Restricted | Yes | Yes | Quarterly |
| SYS-560 | Zendesk #11 | Infrastructure | Arjun Deshpande | Confidential | Yes | Yes | Half-yearly |
| SYS-561 | NetSuite #12 | Marketing | Lakshmi Das | Restricted | Yes | Yes | Quarterly |
| SYS-562 | Gusto Payroll #13 | Security | Kavita Naidu | Internal | Yes | Yes | Annual |
| SYS-563 | Workday #14 | Core Banking | Abhishek Qureshi | Internal | Yes | Yes | Annual |
| SYS-564 | Greenhouse #15 | Core Banking | Vishal Nair | Restricted | Yes | No | Half-yearly |
| SYS-565 | Slack #16 | Support | Vivek Singh | Internal | Yes | Yes | Annual |
| SYS-566 | Zoom #17 | Core Banking | Rohit Sharma | Confidential | Yes | Yes | Half-yearly |
| SYS-567 | Google Workspace #18 | Engineering | Bhavna Singh | Restricted | Yes | Yes | Quarterly |

## 4. Access Control Matrix

The matrix below records the default access level granted to each role for every
system. Exceptions require the system owner's approval.

| System ID | System | Role | Access level |
|---|---|---|---|
| SYS-500 | Okta SSO | Employee | None |
| SYS-500 | Okta SSO | Manager | Read |
| SYS-500 | Okta SSO | Engineer | Write |
| SYS-500 | Okta SSO | Admin | Admin |
| SYS-500 | Okta SSO | Auditor | None |
| SYS-500 | Okta SSO | Contractor | Read |
| SYS-501 | GitHub Enterprise | Employee | Read |
| SYS-501 | GitHub Enterprise | Manager | Write |
| SYS-501 | GitHub Enterprise | Engineer | Admin |
| SYS-501 | GitHub Enterprise | Admin | None |
| SYS-501 | GitHub Enterprise | Auditor | Read |
| SYS-501 | GitHub Enterprise | Contractor | Write |
| SYS-502 | Jenkins CI | Employee | Write |
| SYS-502 | Jenkins CI | Manager | Admin |
| SYS-502 | Jenkins CI | Engineer | None |
| SYS-502 | Jenkins CI | Admin | Read |
| SYS-502 | Jenkins CI | Auditor | Write |
| SYS-502 | Jenkins CI | Contractor | Admin |
| SYS-503 | Jira | Employee | Admin |
| SYS-503 | Jira | Manager | None |
| SYS-503 | Jira | Engineer | Read |
| SYS-503 | Jira | Admin | Write |
| SYS-503 | Jira | Auditor | Admin |
| SYS-503 | Jira | Contractor | None |
| SYS-504 | Confluence | Employee | None |
| SYS-504 | Confluence | Manager | Read |
| SYS-504 | Confluence | Engineer | Write |
| SYS-504 | Confluence | Admin | Admin |
| SYS-504 | Confluence | Auditor | None |
| SYS-504 | Confluence | Contractor | Read |
| SYS-505 | Datadog | Employee | Read |
| SYS-505 | Datadog | Manager | Write |
| SYS-505 | Datadog | Engineer | Admin |
| SYS-505 | Datadog | Admin | None |
| SYS-505 | Datadog | Auditor | Read |
| SYS-505 | Datadog | Contractor | Write |
| SYS-506 | Snowflake | Employee | Write |
| SYS-506 | Snowflake | Manager | Admin |
| SYS-506 | Snowflake | Engineer | None |
| SYS-506 | Snowflake | Admin | Read |
| SYS-506 | Snowflake | Auditor | Write |
| SYS-506 | Snowflake | Contractor | Admin |
| SYS-507 | dbt Cloud | Employee | Admin |
| SYS-507 | dbt Cloud | Manager | None |
| SYS-507 | dbt Cloud | Engineer | Read |
| SYS-507 | dbt Cloud | Admin | Write |
| SYS-507 | dbt Cloud | Auditor | Admin |
| SYS-507 | dbt Cloud | Contractor | None |
| SYS-508 | Airflow | Employee | None |
| SYS-508 | Airflow | Manager | Read |
| SYS-508 | Airflow | Engineer | Write |
| SYS-508 | Airflow | Admin | Admin |
| SYS-508 | Airflow | Auditor | None |
| SYS-508 | Airflow | Contractor | Read |
| SYS-509 | Salesforce | Employee | Read |
| SYS-509 | Salesforce | Manager | Write |
| SYS-509 | Salesforce | Engineer | Admin |
| SYS-509 | Salesforce | Admin | None |
| SYS-509 | Salesforce | Auditor | Read |
| SYS-509 | Salesforce | Contractor | Write |
| SYS-510 | Zendesk | Employee | Write |
| SYS-510 | Zendesk | Manager | Admin |
| SYS-510 | Zendesk | Engineer | None |
| SYS-510 | Zendesk | Admin | Read |
| SYS-510 | Zendesk | Auditor | Write |
| SYS-510 | Zendesk | Contractor | Admin |
| SYS-511 | NetSuite | Employee | Admin |
| SYS-511 | NetSuite | Manager | None |
| SYS-511 | NetSuite | Engineer | Read |
| SYS-511 | NetSuite | Admin | Write |
| SYS-511 | NetSuite | Auditor | Admin |
| SYS-511 | NetSuite | Contractor | None |
| SYS-512 | Gusto Payroll | Employee | None |
| SYS-512 | Gusto Payroll | Manager | Read |
| SYS-512 | Gusto Payroll | Engineer | Write |
| SYS-512 | Gusto Payroll | Admin | Admin |
| SYS-512 | Gusto Payroll | Auditor | None |
| SYS-512 | Gusto Payroll | Contractor | Read |
| SYS-513 | Workday | Employee | Read |
| SYS-513 | Workday | Manager | Write |
| SYS-513 | Workday | Engineer | Admin |
| SYS-513 | Workday | Admin | None |
| SYS-513 | Workday | Auditor | Read |
| SYS-513 | Workday | Contractor | Write |
| SYS-514 | Greenhouse | Employee | Write |
| SYS-514 | Greenhouse | Manager | Admin |
| SYS-514 | Greenhouse | Engineer | None |
| SYS-514 | Greenhouse | Admin | Read |
| SYS-514 | Greenhouse | Auditor | Write |
| SYS-514 | Greenhouse | Contractor | Admin |
| SYS-515 | Slack | Employee | Admin |
| SYS-515 | Slack | Manager | None |
| SYS-515 | Slack | Engineer | Read |
| SYS-515 | Slack | Admin | Write |
| SYS-515 | Slack | Auditor | Admin |
| SYS-515 | Slack | Contractor | None |
| SYS-516 | Zoom | Employee | None |
| SYS-516 | Zoom | Manager | Read |
| SYS-516 | Zoom | Engineer | Write |
| SYS-516 | Zoom | Admin | Admin |
| SYS-516 | Zoom | Auditor | None |
| SYS-516 | Zoom | Contractor | Read |
| SYS-517 | Google Workspace | Employee | Read |
| SYS-517 | Google Workspace | Manager | Write |
| SYS-517 | Google Workspace | Engineer | Admin |
| SYS-517 | Google Workspace | Admin | None |
| SYS-517 | Google Workspace | Auditor | Read |
| SYS-517 | Google Workspace | Contractor | Write |
| SYS-518 | AWS Console | Employee | Write |
| SYS-518 | AWS Console | Manager | Admin |
| SYS-518 | AWS Console | Engineer | None |
| SYS-518 | AWS Console | Admin | Read |
| SYS-518 | AWS Console | Auditor | Write |
| SYS-518 | AWS Console | Contractor | Admin |
| SYS-519 | Azure Portal | Employee | Admin |
| SYS-519 | Azure Portal | Manager | None |
| SYS-519 | Azure Portal | Engineer | Read |
| SYS-519 | Azure Portal | Admin | Write |
| SYS-519 | Azure Portal | Auditor | Admin |
| SYS-519 | Azure Portal | Contractor | None |
| SYS-520 | Cloudflare | Employee | None |
| SYS-520 | Cloudflare | Manager | Read |
| SYS-520 | Cloudflare | Engineer | Write |
| SYS-520 | Cloudflare | Admin | Admin |
| SYS-520 | Cloudflare | Auditor | None |
| SYS-520 | Cloudflare | Contractor | Read |
| SYS-521 | Vault | Employee | Read |
| SYS-521 | Vault | Manager | Write |
| SYS-521 | Vault | Engineer | Admin |
| SYS-521 | Vault | Admin | None |
| SYS-521 | Vault | Auditor | Read |
| SYS-521 | Vault | Contractor | Write |
| SYS-522 | PagerDuty | Employee | Write |
| SYS-522 | PagerDuty | Manager | Admin |
| SYS-522 | PagerDuty | Engineer | None |
| SYS-522 | PagerDuty | Admin | Read |
| SYS-522 | PagerDuty | Auditor | Write |
| SYS-522 | PagerDuty | Contractor | Admin |
| SYS-523 | Grafana | Employee | Admin |
| SYS-523 | Grafana | Manager | None |
| SYS-523 | Grafana | Engineer | Read |
| SYS-523 | Grafana | Admin | Write |
| SYS-523 | Grafana | Auditor | Admin |
| SYS-523 | Grafana | Contractor | None |
| SYS-524 | Prometheus | Employee | None |
| SYS-524 | Prometheus | Manager | Read |
| SYS-524 | Prometheus | Engineer | Write |
| SYS-524 | Prometheus | Admin | Admin |
| SYS-524 | Prometheus | Auditor | None |
| SYS-524 | Prometheus | Contractor | Read |
| SYS-525 | Kubernetes Prod | Employee | Read |
| SYS-525 | Kubernetes Prod | Manager | Write |
| SYS-525 | Kubernetes Prod | Engineer | Admin |
| SYS-525 | Kubernetes Prod | Admin | None |
| SYS-525 | Kubernetes Prod | Auditor | Read |
| SYS-525 | Kubernetes Prod | Contractor | Write |
| SYS-526 | Kubernetes Staging | Employee | Write |
| SYS-526 | Kubernetes Staging | Manager | Admin |
| SYS-526 | Kubernetes Staging | Engineer | None |
| SYS-526 | Kubernetes Staging | Admin | Read |
| SYS-526 | Kubernetes Staging | Auditor | Write |
| SYS-526 | Kubernetes Staging | Contractor | Admin |
| SYS-527 | Postgres Prod | Employee | Admin |
| SYS-527 | Postgres Prod | Manager | None |
| SYS-527 | Postgres Prod | Engineer | Read |
| SYS-527 | Postgres Prod | Admin | Write |
| SYS-527 | Postgres Prod | Auditor | Admin |
| SYS-527 | Postgres Prod | Contractor | None |
| SYS-528 | Redis Cache | Employee | None |
| SYS-528 | Redis Cache | Manager | Read |
| SYS-528 | Redis Cache | Engineer | Write |
| SYS-528 | Redis Cache | Admin | Admin |
| SYS-528 | Redis Cache | Auditor | None |
| SYS-528 | Redis Cache | Contractor | Read |
| SYS-529 | Kafka Cluster | Employee | Read |
| SYS-529 | Kafka Cluster | Manager | Write |
| SYS-529 | Kafka Cluster | Engineer | Admin |
| SYS-529 | Kafka Cluster | Admin | None |
| SYS-529 | Kafka Cluster | Auditor | Read |
| SYS-529 | Kafka Cluster | Contractor | Write |
| SYS-530 | S3 Data Lake | Employee | Write |
| SYS-530 | S3 Data Lake | Manager | Admin |
| SYS-530 | S3 Data Lake | Engineer | None |
| SYS-530 | S3 Data Lake | Admin | Read |
| SYS-530 | S3 Data Lake | Auditor | Write |
| SYS-530 | S3 Data Lake | Contractor | Admin |
| SYS-531 | MLflow | Employee | Admin |
| SYS-531 | MLflow | Manager | None |
| SYS-531 | MLflow | Engineer | Read |
| SYS-531 | MLflow | Admin | Write |
| SYS-531 | MLflow | Auditor | Admin |
| SYS-531 | MLflow | Contractor | None |
| SYS-532 | SageMaker | Employee | None |
| SYS-532 | SageMaker | Manager | Read |
| SYS-532 | SageMaker | Engineer | Write |
| SYS-532 | SageMaker | Admin | Admin |
| SYS-532 | SageMaker | Auditor | None |
| SYS-532 | SageMaker | Contractor | Read |
| SYS-533 | Looker | Employee | Read |
| SYS-533 | Looker | Manager | Write |
| SYS-533 | Looker | Engineer | Admin |
| SYS-533 | Looker | Admin | None |
| SYS-533 | Looker | Auditor | Read |
| SYS-533 | Looker | Contractor | Write |
| SYS-534 | Tableau | Employee | Write |
| SYS-534 | Tableau | Manager | Admin |
| SYS-534 | Tableau | Engineer | None |
| SYS-534 | Tableau | Admin | Read |
| SYS-534 | Tableau | Auditor | Write |
| SYS-534 | Tableau | Contractor | Admin |
| SYS-535 | Figma | Employee | Admin |
| SYS-535 | Figma | Manager | None |
| SYS-535 | Figma | Engineer | Read |
| SYS-535 | Figma | Admin | Write |
| SYS-535 | Figma | Auditor | Admin |
| SYS-535 | Figma | Contractor | None |
| SYS-536 | Miro | Employee | None |
| SYS-536 | Miro | Manager | Read |
| SYS-536 | Miro | Engineer | Write |
| SYS-536 | Miro | Admin | Admin |
| SYS-536 | Miro | Auditor | None |
| SYS-536 | Miro | Contractor | Read |
| SYS-537 | Notion | Employee | Read |
| SYS-537 | Notion | Manager | Write |
| SYS-537 | Notion | Engineer | Admin |
| SYS-537 | Notion | Admin | None |
| SYS-537 | Notion | Auditor | Read |
| SYS-537 | Notion | Contractor | Write |
| SYS-538 | DocuSign | Employee | Write |
| SYS-538 | DocuSign | Manager | Admin |
| SYS-538 | DocuSign | Engineer | None |
| SYS-538 | DocuSign | Admin | Read |
| SYS-538 | DocuSign | Auditor | Write |
| SYS-538 | DocuSign | Contractor | Admin |
| SYS-539 | Concur Expenses | Employee | Admin |
| SYS-539 | Concur Expenses | Manager | None |
| SYS-539 | Concur Expenses | Engineer | Read |
| SYS-539 | Concur Expenses | Admin | Write |
| SYS-539 | Concur Expenses | Auditor | Admin |
| SYS-539 | Concur Expenses | Contractor | None |
| SYS-540 | Okta Verify | Employee | None |
| SYS-540 | Okta Verify | Manager | Read |
| SYS-540 | Okta Verify | Engineer | Write |
| SYS-540 | Okta Verify | Admin | Admin |
| SYS-540 | Okta Verify | Auditor | None |
| SYS-540 | Okta Verify | Contractor | Read |
| SYS-541 | Duo MFA | Employee | Read |
| SYS-541 | Duo MFA | Manager | Write |
| SYS-541 | Duo MFA | Engineer | Admin |
| SYS-541 | Duo MFA | Admin | None |
| SYS-541 | Duo MFA | Auditor | Read |
| SYS-541 | Duo MFA | Contractor | Write |
| SYS-542 | CrowdStrike EDR | Employee | Write |
| SYS-542 | CrowdStrike EDR | Manager | Admin |
| SYS-542 | CrowdStrike EDR | Engineer | None |
| SYS-542 | CrowdStrike EDR | Admin | Read |
| SYS-542 | CrowdStrike EDR | Auditor | Write |
| SYS-542 | CrowdStrike EDR | Contractor | Admin |
| SYS-543 | Nessus Scanner | Employee | Admin |
| SYS-543 | Nessus Scanner | Manager | None |
| SYS-543 | Nessus Scanner | Engineer | Read |
| SYS-543 | Nessus Scanner | Admin | Write |
| SYS-543 | Nessus Scanner | Auditor | Admin |
| SYS-543 | Nessus Scanner | Contractor | None |
| SYS-544 | Splunk SIEM | Employee | None |
| SYS-544 | Splunk SIEM | Manager | Read |
| SYS-544 | Splunk SIEM | Engineer | Write |
| SYS-544 | Splunk SIEM | Admin | Admin |
| SYS-544 | Splunk SIEM | Auditor | None |
| SYS-544 | Splunk SIEM | Contractor | Read |
| SYS-545 | Wiz CSPM | Employee | Read |
| SYS-545 | Wiz CSPM | Manager | Write |
| SYS-545 | Wiz CSPM | Engineer | Admin |
| SYS-545 | Wiz CSPM | Admin | None |
| SYS-545 | Wiz CSPM | Auditor | Read |
| SYS-545 | Wiz CSPM | Contractor | Write |
| SYS-546 | Tenable | Employee | Write |
| SYS-546 | Tenable | Manager | Admin |
| SYS-546 | Tenable | Engineer | None |
| SYS-546 | Tenable | Admin | Read |
| SYS-546 | Tenable | Auditor | Write |
| SYS-546 | Tenable | Contractor | Admin |
| SYS-547 | Aqua Security | Employee | Admin |
| SYS-547 | Aqua Security | Manager | None |
| SYS-547 | Aqua Security | Engineer | Read |
| SYS-547 | Aqua Security | Admin | Write |
| SYS-547 | Aqua Security | Auditor | Admin |
| SYS-547 | Aqua Security | Contractor | None |
| SYS-548 | Snyk | Employee | None |
| SYS-548 | Snyk | Manager | Read |
| SYS-548 | Snyk | Engineer | Write |
| SYS-548 | Snyk | Admin | Admin |
| SYS-548 | Snyk | Auditor | None |
| SYS-548 | Snyk | Contractor | Read |
| SYS-549 | GitHub Actions | Employee | Read |
| SYS-549 | GitHub Actions | Manager | Write |
| SYS-549 | GitHub Actions | Engineer | Admin |
| SYS-549 | GitHub Actions | Admin | None |
| SYS-549 | GitHub Actions | Auditor | Read |
| SYS-549 | GitHub Actions | Contractor | Write |
| SYS-550 | Okta SSO #1 | Employee | Write |
| SYS-550 | Okta SSO #1 | Manager | Admin |
| SYS-550 | Okta SSO #1 | Engineer | None |
| SYS-550 | Okta SSO #1 | Admin | Read |
| SYS-550 | Okta SSO #1 | Auditor | Write |
| SYS-550 | Okta SSO #1 | Contractor | Admin |
| SYS-551 | GitHub Enterprise #2 | Employee | Admin |
| SYS-551 | GitHub Enterprise #2 | Manager | None |
| SYS-551 | GitHub Enterprise #2 | Engineer | Read |
| SYS-551 | GitHub Enterprise #2 | Admin | Write |
| SYS-551 | GitHub Enterprise #2 | Auditor | Admin |
| SYS-551 | GitHub Enterprise #2 | Contractor | None |
| SYS-552 | Jenkins CI #3 | Employee | None |
| SYS-552 | Jenkins CI #3 | Manager | Read |
| SYS-552 | Jenkins CI #3 | Engineer | Write |
| SYS-552 | Jenkins CI #3 | Admin | Admin |
| SYS-552 | Jenkins CI #3 | Auditor | None |
| SYS-552 | Jenkins CI #3 | Contractor | Read |
| SYS-553 | Jira #4 | Employee | Read |
| SYS-553 | Jira #4 | Manager | Write |
| SYS-553 | Jira #4 | Engineer | Admin |
| SYS-553 | Jira #4 | Admin | None |
| SYS-553 | Jira #4 | Auditor | Read |
| SYS-553 | Jira #4 | Contractor | Write |
| SYS-554 | Confluence #5 | Employee | Write |
| SYS-554 | Confluence #5 | Manager | Admin |
| SYS-554 | Confluence #5 | Engineer | None |
| SYS-554 | Confluence #5 | Admin | Read |
| SYS-554 | Confluence #5 | Auditor | Write |
| SYS-554 | Confluence #5 | Contractor | Admin |
| SYS-555 | Datadog #6 | Employee | Admin |
| SYS-555 | Datadog #6 | Manager | None |
| SYS-555 | Datadog #6 | Engineer | Read |
| SYS-555 | Datadog #6 | Admin | Write |
| SYS-555 | Datadog #6 | Auditor | Admin |
| SYS-555 | Datadog #6 | Contractor | None |
| SYS-556 | Snowflake #7 | Employee | None |
| SYS-556 | Snowflake #7 | Manager | Read |
| SYS-556 | Snowflake #7 | Engineer | Write |
| SYS-556 | Snowflake #7 | Admin | Admin |
| SYS-556 | Snowflake #7 | Auditor | None |
| SYS-556 | Snowflake #7 | Contractor | Read |
| SYS-557 | dbt Cloud #8 | Employee | Read |
| SYS-557 | dbt Cloud #8 | Manager | Write |
| SYS-557 | dbt Cloud #8 | Engineer | Admin |
| SYS-557 | dbt Cloud #8 | Admin | None |
| SYS-557 | dbt Cloud #8 | Auditor | Read |
| SYS-557 | dbt Cloud #8 | Contractor | Write |
| SYS-558 | Airflow #9 | Employee | Write |
| SYS-558 | Airflow #9 | Manager | Admin |
| SYS-558 | Airflow #9 | Engineer | None |
| SYS-558 | Airflow #9 | Admin | Read |
| SYS-558 | Airflow #9 | Auditor | Write |
| SYS-558 | Airflow #9 | Contractor | Admin |
| SYS-559 | Salesforce #10 | Employee | Admin |
| SYS-559 | Salesforce #10 | Manager | None |
| SYS-559 | Salesforce #10 | Engineer | Read |
| SYS-559 | Salesforce #10 | Admin | Write |
| SYS-559 | Salesforce #10 | Auditor | Admin |
| SYS-559 | Salesforce #10 | Contractor | None |
| SYS-560 | Zendesk #11 | Employee | None |
| SYS-560 | Zendesk #11 | Manager | Read |
| SYS-560 | Zendesk #11 | Engineer | Write |
| SYS-560 | Zendesk #11 | Admin | Admin |
| SYS-560 | Zendesk #11 | Auditor | None |
| SYS-560 | Zendesk #11 | Contractor | Read |
| SYS-561 | NetSuite #12 | Employee | Read |
| SYS-561 | NetSuite #12 | Manager | Write |
| SYS-561 | NetSuite #12 | Engineer | Admin |
| SYS-561 | NetSuite #12 | Admin | None |
| SYS-561 | NetSuite #12 | Auditor | Read |
| SYS-561 | NetSuite #12 | Contractor | Write |
| SYS-562 | Gusto Payroll #13 | Employee | Write |
| SYS-562 | Gusto Payroll #13 | Manager | Admin |
| SYS-562 | Gusto Payroll #13 | Engineer | None |
| SYS-562 | Gusto Payroll #13 | Admin | Read |
| SYS-562 | Gusto Payroll #13 | Auditor | Write |
| SYS-562 | Gusto Payroll #13 | Contractor | Admin |
| SYS-563 | Workday #14 | Employee | Admin |
| SYS-563 | Workday #14 | Manager | None |
| SYS-563 | Workday #14 | Engineer | Read |
| SYS-563 | Workday #14 | Admin | Write |
| SYS-563 | Workday #14 | Auditor | Admin |
| SYS-563 | Workday #14 | Contractor | None |
| SYS-564 | Greenhouse #15 | Employee | None |
| SYS-564 | Greenhouse #15 | Manager | Read |
| SYS-564 | Greenhouse #15 | Engineer | Write |
| SYS-564 | Greenhouse #15 | Admin | Admin |
| SYS-564 | Greenhouse #15 | Auditor | None |
| SYS-564 | Greenhouse #15 | Contractor | Read |
| SYS-565 | Slack #16 | Employee | Read |
| SYS-565 | Slack #16 | Manager | Write |
| SYS-565 | Slack #16 | Engineer | Admin |
| SYS-565 | Slack #16 | Admin | None |
| SYS-565 | Slack #16 | Auditor | Read |
| SYS-565 | Slack #16 | Contractor | Write |
| SYS-566 | Zoom #17 | Employee | Write |
| SYS-566 | Zoom #17 | Manager | Admin |
| SYS-566 | Zoom #17 | Engineer | None |
| SYS-566 | Zoom #17 | Admin | Read |
| SYS-566 | Zoom #17 | Auditor | Write |
| SYS-566 | Zoom #17 | Contractor | Admin |
| SYS-567 | Google Workspace #18 | Employee | Admin |
| SYS-567 | Google Workspace #18 | Manager | None |
| SYS-567 | Google Workspace #18 | Engineer | Read |
| SYS-567 | Google Workspace #18 | Admin | Write |
| SYS-567 | Google Workspace #18 | Auditor | Admin |
| SYS-567 | Google Workspace #18 | Contractor | None |

## 5. Control Catalogue

### 5.1 Access Control

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-ACC-001 | Access Control controls shall be reviewed and approved by the system owner. | Continuous | Neha Qureshi | Signed register |
| CTRL-ACC-016 | Access Control controls shall be approved by the Head of Information Security. | Monthly | Payal Banerjee | Screenshot |
| CTRL-ACC-031 | Access Control controls shall be reviewed and approved by the system owner. | Continuous | Vishal Chopra | Log export |
| CTRL-ACC-046 | Access Control controls shall be approved by the Head of Information Security. | Monthly | Kabir Naidu | Ticket trail |
| CTRL-ACC-061 | Access Control controls shall be reviewed and approved by the system owner. | Continuous | Rahul Gupta | Report |
| CTRL-ACC-076 | Access Control controls shall be approved by the Head of Information Security. | Monthly | Farhan Qureshi | Signed register |
| CTRL-ACC-091 | Access Control controls shall be reviewed and approved by the system owner. | Continuous | Rahul Gupta | Report |
| CTRL-ACC-106 | Access Control controls shall be approved by the Head of Information Security. | Monthly | Raghav Saxena | Ticket trail |
| CTRL-ACC-121 | Access Control controls shall be reviewed and approved by the system owner. | Continuous | Farhan Qureshi | Report |
| CTRL-ACC-136 | Access Control controls shall be approved by the Head of Information Security. | Monthly | Pallavi Singh | Log export |

### 5.2 Asset Management

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-ASS-002 | Asset Management controls shall be tested at least once per audit cycle. | Daily | Yash Nair | Log export |
| CTRL-ASS-017 | Asset Management controls shall require multi-factor authentication. | Quarterly | Raghav Saxena | Report |
| CTRL-ASS-032 | Asset Management controls shall be tested at least once per audit cycle. | Daily | Meera Chatterjee | Ticket trail |
| CTRL-ASS-047 | Asset Management controls shall require multi-factor authentication. | Quarterly | Sameer Rao | Log export |
| CTRL-ASS-062 | Asset Management controls shall be tested at least once per audit cycle. | Daily | Lakshmi Deshpande | Screenshot |
| CTRL-ASS-077 | Asset Management controls shall require multi-factor authentication. | Quarterly | Sneha Kulkarni | Signed register |
| CTRL-ASS-092 | Asset Management controls shall be tested at least once per audit cycle. | Daily | Payal Banerjee | Report |
| CTRL-ASS-107 | Asset Management controls shall require multi-factor authentication. | Quarterly | Shalini Kulkarni | Signed register |
| CTRL-ASS-122 | Asset Management controls shall be tested at least once per audit cycle. | Daily | Nandini Kulkarni | Report |
| CTRL-ASS-137 | Asset Management controls shall require multi-factor authentication. | Quarterly | Siddharth Banerjee | Signed register |

### 5.3 Cryptography

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-CRY-003 | Cryptography controls shall be monitored continuously and alerted on deviation. | Weekly | Raghav Saxena | Screenshot |
| CTRL-CRY-018 | Cryptography controls shall be enforced through automated policy controls. | Annual | Gaurav Das | Screenshot |
| CTRL-CRY-033 | Cryptography controls shall be monitored continuously and alerted on deviation. | Weekly | Kritika Rao | Report |
| CTRL-CRY-048 | Cryptography controls shall be enforced through automated policy controls. | Annual | Sameer Rao | Signed register |
| CTRL-CRY-063 | Cryptography controls shall be monitored continuously and alerted on deviation. | Weekly | Lakshmi Das | Report |
| CTRL-CRY-078 | Cryptography controls shall be enforced through automated policy controls. | Annual | Lakshmi Deshpande | Screenshot |
| CTRL-CRY-093 | Cryptography controls shall be monitored continuously and alerted on deviation. | Weekly | Raghav Saxena | Log export |
| CTRL-CRY-108 | Cryptography controls shall be enforced through automated policy controls. | Annual | Sameer Rao | Signed register |
| CTRL-CRY-123 | Cryptography controls shall be monitored continuously and alerted on deviation. | Weekly | Dev Nair | Report |
| CTRL-CRY-138 | Cryptography controls shall be enforced through automated policy controls. | Annual | Vivek Singh | Ticket trail |

### 5.4 Physical Security

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-PHY-004 | Physical Security controls shall be encrypted at rest and in transit. | Monthly | Vivek Singh | Signed register |
| CTRL-PHY-019 | Physical Security controls shall be documented in the control register. | Continuous | Amit Reddy | Screenshot |
| CTRL-PHY-034 | Physical Security controls shall be encrypted at rest and in transit. | Monthly | Vivek Raghavan | Log export |
| CTRL-PHY-049 | Physical Security controls shall be documented in the control register. | Continuous | Rakesh Kulkarni | Screenshot |
| CTRL-PHY-064 | Physical Security controls shall be encrypted at rest and in transit. | Monthly | Siddharth Banerjee | Report |
| CTRL-PHY-079 | Physical Security controls shall be documented in the control register. | Continuous | Sonal Reddy | Report |
| CTRL-PHY-094 | Physical Security controls shall be encrypted at rest and in transit. | Monthly | Sanya Trivedi | Log export |
| CTRL-PHY-109 | Physical Security controls shall be documented in the control register. | Continuous | Siddharth Banerjee | Signed register |
| CTRL-PHY-124 | Physical Security controls shall be encrypted at rest and in transit. | Monthly | Raghav Saxena | Report |
| CTRL-PHY-139 | Physical Security controls shall be documented in the control register. | Continuous | Bhavna Singh | Screenshot |

### 5.5 Operations Security

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-OPE-005 | Operations Security controls shall be logged and retained for 90 days. | Quarterly | Sanya Trivedi | Screenshot |
| CTRL-OPE-020 | Operations Security controls shall follow the principle of least privilege. | Daily | Rahul Gupta | Report |
| CTRL-OPE-035 | Operations Security controls shall be logged and retained for 90 days. | Quarterly | Lakshmi Deshpande | Report |
| CTRL-OPE-050 | Operations Security controls shall follow the principle of least privilege. | Daily | Kavya Qureshi | Log export |
| CTRL-OPE-065 | Operations Security controls shall be logged and retained for 90 days. | Quarterly | Kritika Rao | Screenshot |
| CTRL-OPE-080 | Operations Security controls shall follow the principle of least privilege. | Daily | Rakesh Kulkarni | Log export |
| CTRL-OPE-095 | Operations Security controls shall be logged and retained for 90 days. | Quarterly | Kritika Rao | Ticket trail |
| CTRL-OPE-110 | Operations Security controls shall follow the principle of least privilege. | Daily | Shreya Nair | Screenshot |
| CTRL-OPE-125 | Operations Security controls shall be logged and retained for 90 days. | Quarterly | Vishal Chopra | Screenshot |
| CTRL-OPE-140 | Operations Security controls shall follow the principle of least privilege. | Daily | Amit Reddy | Signed register |

### 5.6 Communications Security

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-COM-006 | Communications Security controls shall be approved by the Head of Information Security. | Annual | Sneha Kulkarni | Log export |
| CTRL-COM-021 | Communications Security controls shall be reviewed and approved by the system owner. | Weekly | Rakesh Kulkarni | Screenshot |
| CTRL-COM-036 | Communications Security controls shall be approved by the Head of Information Security. | Annual | Meera Chatterjee | Ticket trail |
| CTRL-COM-051 | Communications Security controls shall be reviewed and approved by the system owner. | Weekly | Kabir Naidu | Ticket trail |
| CTRL-COM-066 | Communications Security controls shall be approved by the Head of Information Security. | Annual | Gaurav Das | Screenshot |
| CTRL-COM-081 | Communications Security controls shall be reviewed and approved by the system owner. | Weekly | Meera Chatterjee | Screenshot |
| CTRL-COM-096 | Communications Security controls shall be approved by the Head of Information Security. | Annual | Dev Nair | Screenshot |
| CTRL-COM-111 | Communications Security controls shall be reviewed and approved by the system owner. | Weekly | Lakshmi Das | Ticket trail |
| CTRL-COM-126 | Communications Security controls shall be approved by the Head of Information Security. | Annual | Kritika Rao | Ticket trail |
| CTRL-COM-141 | Communications Security controls shall be reviewed and approved by the system owner. | Weekly | Neha Qureshi | Report |

### 5.7 Supplier Relations

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-SUP-007 | Supplier Relations controls shall require multi-factor authentication. | Continuous | Vivek Singh | Log export |
| CTRL-SUP-022 | Supplier Relations controls shall be tested at least once per audit cycle. | Monthly | Shreya Nair | Ticket trail |
| CTRL-SUP-037 | Supplier Relations controls shall require multi-factor authentication. | Continuous | Rakesh Kulkarni | Signed register |
| CTRL-SUP-052 | Supplier Relations controls shall be tested at least once per audit cycle. | Monthly | Meera Chatterjee | Ticket trail |
| CTRL-SUP-067 | Supplier Relations controls shall require multi-factor authentication. | Continuous | Bhavna Singh | Report |
| CTRL-SUP-082 | Supplier Relations controls shall be tested at least once per audit cycle. | Monthly | Yash Nair | Report |
| CTRL-SUP-097 | Supplier Relations controls shall require multi-factor authentication. | Continuous | Yash Nair | Signed register |
| CTRL-SUP-112 | Supplier Relations controls shall be tested at least once per audit cycle. | Monthly | Lakshmi Das | Report |
| CTRL-SUP-127 | Supplier Relations controls shall require multi-factor authentication. | Continuous | Siddharth Banerjee | Signed register |
| CTRL-SUP-142 | Supplier Relations controls shall be tested at least once per audit cycle. | Monthly | Vivek Raghavan | Screenshot |

### 5.8 Incident Management

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-INC-008 | Incident Management controls shall be enforced through automated policy controls. | Daily | Nandini Kulkarni | Signed register |
| CTRL-INC-023 | Incident Management controls shall be monitored continuously and alerted on deviation. | Quarterly | Payal Banerjee | Log export |
| CTRL-INC-038 | Incident Management controls shall be enforced through automated policy controls. | Daily | Raghav Saxena | Ticket trail |
| CTRL-INC-053 | Incident Management controls shall be monitored continuously and alerted on deviation. | Quarterly | Kavita Nair | Screenshot |
| CTRL-INC-068 | Incident Management controls shall be enforced through automated policy controls. | Daily | Payal Banerjee | Log export |
| CTRL-INC-083 | Incident Management controls shall be monitored continuously and alerted on deviation. | Quarterly | Abhishek Qureshi | Log export |
| CTRL-INC-098 | Incident Management controls shall be enforced through automated policy controls. | Daily | Pallavi Singh | Signed register |
| CTRL-INC-113 | Incident Management controls shall be monitored continuously and alerted on deviation. | Quarterly | Vishal Chopra | Signed register |
| CTRL-INC-128 | Incident Management controls shall be enforced through automated policy controls. | Daily | Yash Nair | Report |
| CTRL-INC-143 | Incident Management controls shall be monitored continuously and alerted on deviation. | Quarterly | Siddharth Banerjee | Ticket trail |

### 5.9 Business Continuity

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-BUS-009 | Business Continuity controls shall be documented in the control register. | Weekly | Rahul Joshi | Report |
| CTRL-BUS-024 | Business Continuity controls shall be encrypted at rest and in transit. | Annual | Raghav Saxena | Signed register |
| CTRL-BUS-039 | Business Continuity controls shall be documented in the control register. | Weekly | Farhan Qureshi | Signed register |
| CTRL-BUS-054 | Business Continuity controls shall be encrypted at rest and in transit. | Annual | Shalini Kulkarni | Log export |
| CTRL-BUS-069 | Business Continuity controls shall be documented in the control register. | Weekly | Shreya Nair | Log export |
| CTRL-BUS-084 | Business Continuity controls shall be encrypted at rest and in transit. | Annual | Abhishek Qureshi | Log export |
| CTRL-BUS-099 | Business Continuity controls shall be documented in the control register. | Weekly | Rahul Gupta | Report |
| CTRL-BUS-114 | Business Continuity controls shall be encrypted at rest and in transit. | Annual | Amit Reddy | Report |
| CTRL-BUS-129 | Business Continuity controls shall be documented in the control register. | Weekly | Pallavi Singh | Signed register |
| CTRL-BUS-144 | Business Continuity controls shall be encrypted at rest and in transit. | Annual | Bhavna Singh | Screenshot |

### 5.10 Compliance

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-COM-010 | Compliance controls shall follow the principle of least privilege. | Monthly | Siddharth Banerjee | Ticket trail |
| CTRL-COM-025 | Compliance controls shall be logged and retained for 90 days. | Continuous | Mohit Naidu | Screenshot |
| CTRL-COM-040 | Compliance controls shall follow the principle of least privilege. | Monthly | Kritika Rao | Screenshot |
| CTRL-COM-055 | Compliance controls shall be logged and retained for 90 days. | Continuous | Payal Banerjee | Ticket trail |
| CTRL-COM-070 | Compliance controls shall follow the principle of least privilege. | Monthly | Kavita Nair | Report |
| CTRL-COM-085 | Compliance controls shall be logged and retained for 90 days. | Continuous | Yash Nair | Report |
| CTRL-COM-100 | Compliance controls shall follow the principle of least privilege. | Monthly | Sonal Reddy | Ticket trail |
| CTRL-COM-115 | Compliance controls shall be logged and retained for 90 days. | Continuous | Kavya Qureshi | Log export |
| CTRL-COM-130 | Compliance controls shall follow the principle of least privilege. | Monthly | Kabir Naidu | Log export |

### 5.11 Human Security

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-HUM-011 | Human Security controls shall be reviewed and approved by the system owner. | Quarterly | Sneha Kulkarni | Ticket trail |
| CTRL-HUM-026 | Human Security controls shall be approved by the Head of Information Security. | Daily | Bhavna Singh | Signed register |
| CTRL-HUM-041 | Human Security controls shall be reviewed and approved by the system owner. | Quarterly | Kavita Nair | Report |
| CTRL-HUM-056 | Human Security controls shall be approved by the Head of Information Security. | Daily | Rakesh Kulkarni | Ticket trail |
| CTRL-HUM-071 | Human Security controls shall be reviewed and approved by the system owner. | Quarterly | Shalini Kulkarni | Report |
| CTRL-HUM-086 | Human Security controls shall be approved by the Head of Information Security. | Daily | Kavita Nair | Signed register |
| CTRL-HUM-101 | Human Security controls shall be reviewed and approved by the system owner. | Quarterly | Kavya Qureshi | Ticket trail |
| CTRL-HUM-116 | Human Security controls shall be approved by the Head of Information Security. | Daily | Farhan Qureshi | Report |
| CTRL-HUM-131 | Human Security controls shall be reviewed and approved by the system owner. | Quarterly | Sameer Rao | Ticket trail |

### 5.12 Development Security

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-DEV-012 | Development Security controls shall be tested at least once per audit cycle. | Annual | Kavita Naidu | Log export |
| CTRL-DEV-027 | Development Security controls shall require multi-factor authentication. | Weekly | Siddharth Banerjee | Ticket trail |
| CTRL-DEV-042 | Development Security controls shall be tested at least once per audit cycle. | Annual | Payal Banerjee | Screenshot |
| CTRL-DEV-057 | Development Security controls shall require multi-factor authentication. | Weekly | Gaurav Das | Screenshot |
| CTRL-DEV-072 | Development Security controls shall be tested at least once per audit cycle. | Annual | Rakesh Kulkarni | Signed register |
| CTRL-DEV-087 | Development Security controls shall require multi-factor authentication. | Weekly | Rahul Joshi | Log export |
| CTRL-DEV-102 | Development Security controls shall be tested at least once per audit cycle. | Annual | Rakesh Kulkarni | Report |
| CTRL-DEV-117 | Development Security controls shall require multi-factor authentication. | Weekly | Dev Nair | Report |
| CTRL-DEV-132 | Development Security controls shall be tested at least once per audit cycle. | Annual | Bhavna Singh | Signed register |

### 5.13 Data Privacy

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-DAT-013 | Data Privacy controls shall be monitored continuously and alerted on deviation. | Continuous | Kritika Rao | Log export |
| CTRL-DAT-028 | Data Privacy controls shall be enforced through automated policy controls. | Monthly | Kavita Naidu | Report |
| CTRL-DAT-043 | Data Privacy controls shall be monitored continuously and alerted on deviation. | Continuous | Lakshmi Das | Screenshot |
| CTRL-DAT-058 | Data Privacy controls shall be enforced through automated policy controls. | Monthly | Vishal Chopra | Screenshot |
| CTRL-DAT-073 | Data Privacy controls shall be monitored continuously and alerted on deviation. | Continuous | Vishal Chopra | Log export |
| CTRL-DAT-088 | Data Privacy controls shall be enforced through automated policy controls. | Monthly | Vivek Singh | Signed register |
| CTRL-DAT-103 | Data Privacy controls shall be monitored continuously and alerted on deviation. | Continuous | Kavita Nair | Screenshot |
| CTRL-DAT-118 | Data Privacy controls shall be enforced through automated policy controls. | Monthly | Meera Chatterjee | Screenshot |
| CTRL-DAT-133 | Data Privacy controls shall be monitored continuously and alerted on deviation. | Continuous | Amit Reddy | Ticket trail |

### 5.14 Network Security

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-NET-014 | Network Security controls shall be encrypted at rest and in transit. | Daily | Lakshmi Deshpande | Log export |
| CTRL-NET-029 | Network Security controls shall be documented in the control register. | Quarterly | Dev Nair | Log export |
| CTRL-NET-044 | Network Security controls shall be encrypted at rest and in transit. | Daily | Lakshmi Deshpande | Log export |
| CTRL-NET-059 | Network Security controls shall be documented in the control register. | Quarterly | Farhan Qureshi | Report |
| CTRL-NET-074 | Network Security controls shall be encrypted at rest and in transit. | Daily | Dev Nair | Log export |
| CTRL-NET-089 | Network Security controls shall be documented in the control register. | Quarterly | Meera Chatterjee | Report |
| CTRL-NET-104 | Network Security controls shall be encrypted at rest and in transit. | Daily | Pallavi Singh | Ticket trail |
| CTRL-NET-119 | Network Security controls shall be documented in the control register. | Quarterly | Neha Qureshi | Ticket trail |
| CTRL-NET-134 | Network Security controls shall be encrypted at rest and in transit. | Daily | Sneha Kulkarni | Report |

### 5.15 Endpoint Security

| Control ID | Control statement | Frequency | Owner | Evidence |
|---|---|---|---|---|
| CTRL-END-015 | Endpoint Security controls shall be logged and retained for 90 days. | Weekly | Abhishek Qureshi | Signed register |
| CTRL-END-030 | Endpoint Security controls shall follow the principle of least privilege. | Annual | Mohit Naidu | Screenshot |
| CTRL-END-045 | Endpoint Security controls shall be logged and retained for 90 days. | Weekly | Lakshmi Deshpande | Signed register |
| CTRL-END-060 | Endpoint Security controls shall follow the principle of least privilege. | Annual | Kavya Qureshi | Ticket trail |
| CTRL-END-075 | Endpoint Security controls shall be logged and retained for 90 days. | Weekly | Gaurav Das | Screenshot |
| CTRL-END-090 | Endpoint Security controls shall follow the principle of least privilege. | Annual | Amit Reddy | Signed register |
| CTRL-END-105 | Endpoint Security controls shall be logged and retained for 90 days. | Weekly | Rahul Joshi | Screenshot |
| CTRL-END-120 | Endpoint Security controls shall follow the principle of least privilege. | Annual | Raghav Saxena | Ticket trail |
| CTRL-END-135 | Endpoint Security controls shall be logged and retained for 90 days. | Weekly | Vivek Singh | Screenshot |

## 6. Security Incident Register

| Incident | Date | Category | Severity | Status | Time to resolve |
|---|---|---|---|---|---|
| INC-2000 | 2026-01-01 | Phishing | Low | Closed | 1 h |
| INC-2001 | 2026-02-02 | Malware | Medium | Under investigation | 2 h |
| INC-2002 | 2026-03-03 | Lost device | High | Contained | 3 h |
| INC-2003 | 2026-04-04 | Misconfiguration | Low | Closed | 4 h |
| INC-2004 | 2026-05-05 | Brute force | Medium | Under investigation | 5 h |
| INC-2005 | 2026-06-06 | Data exposure | High | Contained | 6 h |
| INC-2006 | 2026-07-07 | Phishing | Low | Closed | 7 h |
| INC-2007 | 2026-08-08 | Malware | Medium | Under investigation | 8 h |
| INC-2008 | 2026-09-09 | Lost device | High | Contained | 9 h |
| INC-2009 | 2026-10-10 | Misconfiguration | Low | Closed | 10 h |
| INC-2010 | 2026-11-11 | Brute force | Medium | Under investigation | 11 h |
| INC-2011 | 2026-12-12 | Data exposure | High | Contained | 12 h |
| INC-2012 | 2026-01-13 | Phishing | Low | Closed | 13 h |
| INC-2013 | 2026-02-14 | Malware | Medium | Under investigation | 14 h |
| INC-2014 | 2026-03-15 | Lost device | High | Contained | 15 h |
| INC-2015 | 2026-04-16 | Misconfiguration | Low | Closed | 16 h |
| INC-2016 | 2026-05-17 | Brute force | Medium | Under investigation | 17 h |
| INC-2017 | 2026-06-18 | Data exposure | High | Contained | 18 h |
| INC-2018 | 2026-07-19 | Phishing | Low | Closed | 19 h |
| INC-2019 | 2026-08-20 | Malware | Medium | Under investigation | 20 h |
| INC-2020 | 2026-09-21 | Lost device | High | Contained | 21 h |
| INC-2021 | 2026-10-22 | Misconfiguration | Low | Closed | 22 h |
| INC-2022 | 2026-11-23 | Brute force | Medium | Under investigation | 23 h |
| INC-2023 | 2026-12-24 | Data exposure | High | Contained | 24 h |
| INC-2024 | 2026-01-25 | Phishing | Low | Closed | 25 h |
| INC-2025 | 2026-02-26 | Malware | Medium | Under investigation | 26 h |
| INC-2026 | 2026-03-27 | Lost device | High | Contained | 27 h |
| INC-2027 | 2026-04-01 | Misconfiguration | Low | Closed | 28 h |
| INC-2028 | 2026-05-02 | Brute force | Medium | Under investigation | 29 h |
| INC-2029 | 2026-06-03 | Data exposure | High | Contained | 30 h |
| INC-2030 | 2026-07-04 | Phishing | Low | Closed | 31 h |
| INC-2031 | 2026-08-05 | Malware | Medium | Under investigation | 32 h |
| INC-2032 | 2026-09-06 | Lost device | High | Contained | 33 h |
| INC-2033 | 2026-10-07 | Misconfiguration | Low | Closed | 34 h |
| INC-2034 | 2026-11-08 | Brute force | Medium | Under investigation | 35 h |
| INC-2035 | 2026-12-09 | Data exposure | High | Contained | 36 h |
| INC-2036 | 2026-01-10 | Phishing | Low | Closed | 37 h |
| INC-2037 | 2026-02-11 | Malware | Medium | Under investigation | 38 h |
| INC-2038 | 2026-03-12 | Lost device | High | Contained | 39 h |
| INC-2039 | 2026-04-13 | Misconfiguration | Low | Closed | 40 h |
| INC-2040 | 2026-05-14 | Brute force | Medium | Under investigation | 1 h |
| INC-2041 | 2026-06-15 | Data exposure | High | Contained | 2 h |
| INC-2042 | 2026-07-16 | Phishing | Low | Closed | 3 h |
| INC-2043 | 2026-08-17 | Malware | Medium | Under investigation | 4 h |
| INC-2044 | 2026-09-18 | Lost device | High | Contained | 5 h |
| INC-2045 | 2026-10-19 | Misconfiguration | Low | Closed | 6 h |
| INC-2046 | 2026-11-20 | Brute force | Medium | Under investigation | 7 h |
| INC-2047 | 2026-12-21 | Data exposure | High | Contained | 8 h |
| INC-2048 | 2026-01-22 | Phishing | Low | Closed | 9 h |
| INC-2049 | 2026-02-23 | Malware | Medium | Under investigation | 10 h |
| INC-2050 | 2026-03-24 | Lost device | High | Contained | 11 h |
| INC-2051 | 2026-04-25 | Misconfiguration | Low | Closed | 12 h |
| INC-2052 | 2026-05-26 | Brute force | Medium | Under investigation | 13 h |
| INC-2053 | 2026-06-27 | Data exposure | High | Contained | 14 h |
| INC-2054 | 2026-07-01 | Phishing | Low | Closed | 15 h |
| INC-2055 | 2026-08-02 | Malware | Medium | Under investigation | 16 h |
| INC-2056 | 2026-09-03 | Lost device | High | Contained | 17 h |
| INC-2057 | 2026-10-04 | Misconfiguration | Low | Closed | 18 h |
| INC-2058 | 2026-11-05 | Brute force | Medium | Under investigation | 19 h |
| INC-2059 | 2026-12-06 | Data exposure | High | Contained | 20 h |
| INC-2060 | 2026-01-07 | Phishing | Low | Closed | 21 h |
| INC-2061 | 2026-02-08 | Malware | Medium | Under investigation | 22 h |
| INC-2062 | 2026-03-09 | Lost device | High | Contained | 23 h |
| INC-2063 | 2026-04-10 | Misconfiguration | Low | Closed | 24 h |
| INC-2064 | 2026-05-11 | Brute force | Medium | Under investigation | 25 h |
| INC-2065 | 2026-06-12 | Data exposure | High | Contained | 26 h |
| INC-2066 | 2026-07-13 | Phishing | Low | Closed | 27 h |
| INC-2067 | 2026-08-14 | Malware | Medium | Under investigation | 28 h |
| INC-2068 | 2026-09-15 | Lost device | High | Contained | 29 h |
| INC-2069 | 2026-10-16 | Misconfiguration | Low | Closed | 30 h |
| INC-2070 | 2026-11-17 | Brute force | Medium | Under investigation | 31 h |
| INC-2071 | 2026-12-18 | Data exposure | High | Contained | 32 h |
| INC-2072 | 2026-01-19 | Phishing | Low | Closed | 33 h |
| INC-2073 | 2026-02-20 | Malware | Medium | Under investigation | 34 h |
| INC-2074 | 2026-03-21 | Lost device | High | Contained | 35 h |
| INC-2075 | 2026-04-22 | Misconfiguration | Low | Closed | 36 h |
| INC-2076 | 2026-05-23 | Brute force | Medium | Under investigation | 37 h |
| INC-2077 | 2026-06-24 | Data exposure | High | Contained | 38 h |
| INC-2078 | 2026-07-25 | Phishing | Low | Closed | 39 h |
| INC-2079 | 2026-08-26 | Malware | Medium | Under investigation | 40 h |
| INC-2080 | 2026-09-27 | Lost device | High | Contained | 1 h |
| INC-2081 | 2026-10-01 | Misconfiguration | Low | Closed | 2 h |
| INC-2082 | 2026-11-02 | Brute force | Medium | Under investigation | 3 h |
| INC-2083 | 2026-12-03 | Data exposure | High | Contained | 4 h |

## 7. Training Compliance

| Emp ID | Name | Training | Frequency | Duration | Status |
|---|---|---|---|---|---|
| AD-1001 | Meera Raghavan | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1001 | Meera Raghavan | POSH Awareness | Annual | 45 min | Pending |
| AD-1001 | Meera Raghavan | Code of Conduct | Annual | 30 min | Completed |
| AD-1001 | Meera Raghavan | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1001 | Meera Raghavan | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1001 | Meera Raghavan | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1001 | Meera Raghavan | First Aid Basics | Biennial | 90 min | Pending |
| AD-1001 | Meera Raghavan | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1001 | Meera Raghavan | Secure Code Review | Annual | 90 min | Pending |
| AD-1001 | Meera Raghavan | Customer Empathy | Annual | 60 min | Completed |
| AD-1001 | Meera Raghavan | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1001 | Meera Raghavan | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1001 | Meera Raghavan | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1001 | Meera Raghavan | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1001 | Meera Raghavan | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1002 | Arjun Deshpande | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1002 | Arjun Deshpande | POSH Awareness | Annual | 45 min | Completed |
| AD-1002 | Arjun Deshpande | Code of Conduct | Annual | 30 min | Pending |
| AD-1002 | Arjun Deshpande | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1002 | Arjun Deshpande | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1002 | Arjun Deshpande | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1002 | Arjun Deshpande | First Aid Basics | Biennial | 90 min | Pending |
| AD-1002 | Arjun Deshpande | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1002 | Arjun Deshpande | Secure Code Review | Annual | 90 min | Pending |
| AD-1002 | Arjun Deshpande | Customer Empathy | Annual | 60 min | Completed |
| AD-1002 | Arjun Deshpande | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1002 | Arjun Deshpande | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1002 | Arjun Deshpande | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1002 | Arjun Deshpande | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1002 | Arjun Deshpande | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1003 | Kavita Nair | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1003 | Kavita Nair | POSH Awareness | Annual | 45 min | Completed |
| AD-1003 | Kavita Nair | Code of Conduct | Annual | 30 min | Pending |
| AD-1003 | Kavita Nair | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1003 | Kavita Nair | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1003 | Kavita Nair | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1003 | Kavita Nair | First Aid Basics | Biennial | 90 min | Pending |
| AD-1003 | Kavita Nair | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1003 | Kavita Nair | Secure Code Review | Annual | 90 min | Pending |
| AD-1003 | Kavita Nair | Customer Empathy | Annual | 60 min | Completed |
| AD-1003 | Kavita Nair | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1003 | Kavita Nair | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1003 | Kavita Nair | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1003 | Kavita Nair | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1003 | Kavita Nair | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1004 | Farhan Qureshi | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1004 | Farhan Qureshi | POSH Awareness | Annual | 45 min | Pending |
| AD-1004 | Farhan Qureshi | Code of Conduct | Annual | 30 min | Pending |
| AD-1004 | Farhan Qureshi | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1004 | Farhan Qureshi | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1004 | Farhan Qureshi | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1004 | Farhan Qureshi | First Aid Basics | Biennial | 90 min | Pending |
| AD-1004 | Farhan Qureshi | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1004 | Farhan Qureshi | Secure Code Review | Annual | 90 min | Pending |
| AD-1004 | Farhan Qureshi | Customer Empathy | Annual | 60 min | Pending |
| AD-1004 | Farhan Qureshi | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1004 | Farhan Qureshi | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1004 | Farhan Qureshi | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1004 | Farhan Qureshi | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1004 | Farhan Qureshi | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1005 | Sneha Kulkarni | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1005 | Sneha Kulkarni | POSH Awareness | Annual | 45 min | Pending |
| AD-1005 | Sneha Kulkarni | Code of Conduct | Annual | 30 min | Completed |
| AD-1005 | Sneha Kulkarni | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1005 | Sneha Kulkarni | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1005 | Sneha Kulkarni | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1005 | Sneha Kulkarni | First Aid Basics | Biennial | 90 min | Pending |
| AD-1005 | Sneha Kulkarni | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1005 | Sneha Kulkarni | Secure Code Review | Annual | 90 min | Pending |
| AD-1005 | Sneha Kulkarni | Customer Empathy | Annual | 60 min | Pending |
| AD-1005 | Sneha Kulkarni | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1005 | Sneha Kulkarni | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1005 | Sneha Kulkarni | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1005 | Sneha Kulkarni | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1005 | Sneha Kulkarni | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1006 | Rohit Sharma | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1006 | Rohit Sharma | POSH Awareness | Annual | 45 min | Completed |
| AD-1006 | Rohit Sharma | Code of Conduct | Annual | 30 min | Pending |
| AD-1006 | Rohit Sharma | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1006 | Rohit Sharma | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1006 | Rohit Sharma | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1006 | Rohit Sharma | First Aid Basics | Biennial | 90 min | Pending |
| AD-1006 | Rohit Sharma | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1006 | Rohit Sharma | Secure Code Review | Annual | 90 min | Pending |
| AD-1006 | Rohit Sharma | Customer Empathy | Annual | 60 min | Pending |
| AD-1006 | Rohit Sharma | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1006 | Rohit Sharma | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1006 | Rohit Sharma | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1006 | Rohit Sharma | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1006 | Rohit Sharma | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1007 | Divya Menon | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1007 | Divya Menon | POSH Awareness | Annual | 45 min | Completed |
| AD-1007 | Divya Menon | Code of Conduct | Annual | 30 min | Pending |
| AD-1007 | Divya Menon | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1007 | Divya Menon | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1007 | Divya Menon | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1007 | Divya Menon | First Aid Basics | Biennial | 90 min | Pending |
| AD-1007 | Divya Menon | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1007 | Divya Menon | Secure Code Review | Annual | 90 min | Pending |
| AD-1007 | Divya Menon | Customer Empathy | Annual | 60 min | Pending |
| AD-1007 | Divya Menon | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1007 | Divya Menon | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1007 | Divya Menon | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1007 | Divya Menon | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1007 | Divya Menon | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1008 | Tanmay Bhat | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1008 | Tanmay Bhat | POSH Awareness | Annual | 45 min | Pending |
| AD-1008 | Tanmay Bhat | Code of Conduct | Annual | 30 min | Pending |
| AD-1008 | Tanmay Bhat | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1008 | Tanmay Bhat | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1008 | Tanmay Bhat | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1008 | Tanmay Bhat | First Aid Basics | Biennial | 90 min | Pending |
| AD-1008 | Tanmay Bhat | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1008 | Tanmay Bhat | Secure Code Review | Annual | 90 min | Pending |
| AD-1008 | Tanmay Bhat | Customer Empathy | Annual | 60 min | Pending |
| AD-1008 | Tanmay Bhat | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1008 | Tanmay Bhat | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1008 | Tanmay Bhat | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1008 | Tanmay Bhat | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1008 | Tanmay Bhat | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1009 | Ananya Iyer | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1009 | Ananya Iyer | POSH Awareness | Annual | 45 min | Completed |
| AD-1009 | Ananya Iyer | Code of Conduct | Annual | 30 min | Pending |
| AD-1009 | Ananya Iyer | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1009 | Ananya Iyer | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1009 | Ananya Iyer | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1009 | Ananya Iyer | First Aid Basics | Biennial | 90 min | Pending |
| AD-1009 | Ananya Iyer | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1009 | Ananya Iyer | Secure Code Review | Annual | 90 min | Pending |
| AD-1009 | Ananya Iyer | Customer Empathy | Annual | 60 min | Pending |
| AD-1009 | Ananya Iyer | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1009 | Ananya Iyer | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1009 | Ananya Iyer | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1009 | Ananya Iyer | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1009 | Ananya Iyer | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1010 | Vikram Singh | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1010 | Vikram Singh | POSH Awareness | Annual | 45 min | Pending |
| AD-1010 | Vikram Singh | Code of Conduct | Annual | 30 min | Completed |
| AD-1010 | Vikram Singh | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1010 | Vikram Singh | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1010 | Vikram Singh | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1010 | Vikram Singh | First Aid Basics | Biennial | 90 min | Pending |
| AD-1010 | Vikram Singh | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1010 | Vikram Singh | Secure Code Review | Annual | 90 min | Pending |
| AD-1010 | Vikram Singh | Customer Empathy | Annual | 60 min | Pending |
| AD-1010 | Vikram Singh | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1010 | Vikram Singh | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1010 | Vikram Singh | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1010 | Vikram Singh | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1010 | Vikram Singh | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1011 | Neha Gupta | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1011 | Neha Gupta | POSH Awareness | Annual | 45 min | Completed |
| AD-1011 | Neha Gupta | Code of Conduct | Annual | 30 min | Pending |
| AD-1011 | Neha Gupta | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1011 | Neha Gupta | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1011 | Neha Gupta | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1011 | Neha Gupta | First Aid Basics | Biennial | 90 min | Pending |
| AD-1011 | Neha Gupta | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1011 | Neha Gupta | Secure Code Review | Annual | 90 min | Pending |
| AD-1011 | Neha Gupta | Customer Empathy | Annual | 60 min | Completed |
| AD-1011 | Neha Gupta | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1011 | Neha Gupta | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1011 | Neha Gupta | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1011 | Neha Gupta | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1011 | Neha Gupta | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1012 | Gaurav Naidu | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1012 | Gaurav Naidu | POSH Awareness | Annual | 45 min | Completed |
| AD-1012 | Gaurav Naidu | Code of Conduct | Annual | 30 min | Pending |
| AD-1012 | Gaurav Naidu | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1012 | Gaurav Naidu | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1012 | Gaurav Naidu | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1012 | Gaurav Naidu | First Aid Basics | Biennial | 90 min | Pending |
| AD-1012 | Gaurav Naidu | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1012 | Gaurav Naidu | Secure Code Review | Annual | 90 min | Pending |
| AD-1012 | Gaurav Naidu | Customer Empathy | Annual | 60 min | Completed |
| AD-1012 | Gaurav Naidu | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1012 | Gaurav Naidu | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1012 | Gaurav Naidu | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1012 | Gaurav Naidu | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1012 | Gaurav Naidu | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1013 | Sandeep Deshpande | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1013 | Sandeep Deshpande | POSH Awareness | Annual | 45 min | Completed |
| AD-1013 | Sandeep Deshpande | Code of Conduct | Annual | 30 min | Pending |
| AD-1013 | Sandeep Deshpande | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1013 | Sandeep Deshpande | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1013 | Sandeep Deshpande | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1013 | Sandeep Deshpande | First Aid Basics | Biennial | 90 min | Pending |
| AD-1013 | Sandeep Deshpande | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1013 | Sandeep Deshpande | Secure Code Review | Annual | 90 min | Pending |
| AD-1013 | Sandeep Deshpande | Customer Empathy | Annual | 60 min | Pending |
| AD-1013 | Sandeep Deshpande | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1013 | Sandeep Deshpande | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1013 | Sandeep Deshpande | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1013 | Sandeep Deshpande | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1013 | Sandeep Deshpande | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1014 | Manish Raghavan | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1014 | Manish Raghavan | POSH Awareness | Annual | 45 min | Pending |
| AD-1014 | Manish Raghavan | Code of Conduct | Annual | 30 min | Completed |
| AD-1014 | Manish Raghavan | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1014 | Manish Raghavan | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1014 | Manish Raghavan | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1014 | Manish Raghavan | First Aid Basics | Biennial | 90 min | Pending |
| AD-1014 | Manish Raghavan | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1014 | Manish Raghavan | Secure Code Review | Annual | 90 min | Pending |
| AD-1014 | Manish Raghavan | Customer Empathy | Annual | 60 min | Completed |
| AD-1014 | Manish Raghavan | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1014 | Manish Raghavan | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1014 | Manish Raghavan | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1014 | Manish Raghavan | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1014 | Manish Raghavan | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1015 | Nikhil Sharma | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1015 | Nikhil Sharma | POSH Awareness | Annual | 45 min | Pending |
| AD-1015 | Nikhil Sharma | Code of Conduct | Annual | 30 min | Completed |
| AD-1015 | Nikhil Sharma | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1015 | Nikhil Sharma | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1015 | Nikhil Sharma | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1015 | Nikhil Sharma | First Aid Basics | Biennial | 90 min | Pending |
| AD-1015 | Nikhil Sharma | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1015 | Nikhil Sharma | Secure Code Review | Annual | 90 min | Pending |
| AD-1015 | Nikhil Sharma | Customer Empathy | Annual | 60 min | Completed |
| AD-1015 | Nikhil Sharma | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1015 | Nikhil Sharma | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1015 | Nikhil Sharma | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1015 | Nikhil Sharma | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1015 | Nikhil Sharma | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1016 | Kritika Das | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1016 | Kritika Das | POSH Awareness | Annual | 45 min | Completed |
| AD-1016 | Kritika Das | Code of Conduct | Annual | 30 min | Completed |
| AD-1016 | Kritika Das | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1016 | Kritika Das | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1016 | Kritika Das | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1016 | Kritika Das | First Aid Basics | Biennial | 90 min | Pending |
| AD-1016 | Kritika Das | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1016 | Kritika Das | Secure Code Review | Annual | 90 min | Pending |
| AD-1016 | Kritika Das | Customer Empathy | Annual | 60 min | Pending |
| AD-1016 | Kritika Das | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1016 | Kritika Das | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1016 | Kritika Das | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1016 | Kritika Das | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1016 | Kritika Das | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1017 | Shalini Kulkarni | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1017 | Shalini Kulkarni | POSH Awareness | Annual | 45 min | Completed |
| AD-1017 | Shalini Kulkarni | Code of Conduct | Annual | 30 min | Pending |
| AD-1017 | Shalini Kulkarni | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1017 | Shalini Kulkarni | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1017 | Shalini Kulkarni | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1017 | Shalini Kulkarni | First Aid Basics | Biennial | 90 min | Pending |
| AD-1017 | Shalini Kulkarni | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1017 | Shalini Kulkarni | Secure Code Review | Annual | 90 min | Pending |
| AD-1017 | Shalini Kulkarni | Customer Empathy | Annual | 60 min | Pending |
| AD-1017 | Shalini Kulkarni | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1017 | Shalini Kulkarni | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1017 | Shalini Kulkarni | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1017 | Shalini Kulkarni | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1017 | Shalini Kulkarni | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1018 | Siddharth Banerjee | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1018 | Siddharth Banerjee | POSH Awareness | Annual | 45 min | Pending |
| AD-1018 | Siddharth Banerjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1018 | Siddharth Banerjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1018 | Siddharth Banerjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1018 | Siddharth Banerjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1018 | Siddharth Banerjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1018 | Siddharth Banerjee | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1018 | Siddharth Banerjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1018 | Siddharth Banerjee | Customer Empathy | Annual | 60 min | Pending |
| AD-1018 | Siddharth Banerjee | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1018 | Siddharth Banerjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1018 | Siddharth Banerjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1018 | Siddharth Banerjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1018 | Siddharth Banerjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1019 | Lakshmi Das | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1019 | Lakshmi Das | POSH Awareness | Annual | 45 min | Completed |
| AD-1019 | Lakshmi Das | Code of Conduct | Annual | 30 min | Completed |
| AD-1019 | Lakshmi Das | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1019 | Lakshmi Das | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1019 | Lakshmi Das | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1019 | Lakshmi Das | First Aid Basics | Biennial | 90 min | Pending |
| AD-1019 | Lakshmi Das | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1019 | Lakshmi Das | Secure Code Review | Annual | 90 min | Pending |
| AD-1019 | Lakshmi Das | Customer Empathy | Annual | 60 min | Pending |
| AD-1019 | Lakshmi Das | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1019 | Lakshmi Das | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1019 | Lakshmi Das | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1019 | Lakshmi Das | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1019 | Lakshmi Das | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1020 | Shreya Mukherjee | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1020 | Shreya Mukherjee | POSH Awareness | Annual | 45 min | Completed |
| AD-1020 | Shreya Mukherjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1020 | Shreya Mukherjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1020 | Shreya Mukherjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1020 | Shreya Mukherjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1020 | Shreya Mukherjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1020 | Shreya Mukherjee | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1020 | Shreya Mukherjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1020 | Shreya Mukherjee | Customer Empathy | Annual | 60 min | Completed |
| AD-1020 | Shreya Mukherjee | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1020 | Shreya Mukherjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1020 | Shreya Mukherjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1020 | Shreya Mukherjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1020 | Shreya Mukherjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1021 | Manish Reddy | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1021 | Manish Reddy | POSH Awareness | Annual | 45 min | Pending |
| AD-1021 | Manish Reddy | Code of Conduct | Annual | 30 min | Pending |
| AD-1021 | Manish Reddy | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1021 | Manish Reddy | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1021 | Manish Reddy | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1021 | Manish Reddy | First Aid Basics | Biennial | 90 min | Pending |
| AD-1021 | Manish Reddy | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1021 | Manish Reddy | Secure Code Review | Annual | 90 min | Pending |
| AD-1021 | Manish Reddy | Customer Empathy | Annual | 60 min | Completed |
| AD-1021 | Manish Reddy | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1021 | Manish Reddy | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1021 | Manish Reddy | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1021 | Manish Reddy | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1021 | Manish Reddy | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1022 | Bhavna Kaur | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1022 | Bhavna Kaur | POSH Awareness | Annual | 45 min | Completed |
| AD-1022 | Bhavna Kaur | Code of Conduct | Annual | 30 min | Pending |
| AD-1022 | Bhavna Kaur | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1022 | Bhavna Kaur | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1022 | Bhavna Kaur | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1022 | Bhavna Kaur | First Aid Basics | Biennial | 90 min | Pending |
| AD-1022 | Bhavna Kaur | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1022 | Bhavna Kaur | Secure Code Review | Annual | 90 min | Pending |
| AD-1022 | Bhavna Kaur | Customer Empathy | Annual | 60 min | Pending |
| AD-1022 | Bhavna Kaur | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1022 | Bhavna Kaur | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1022 | Bhavna Kaur | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1022 | Bhavna Kaur | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1022 | Bhavna Kaur | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1023 | Kritika Chatterjee | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1023 | Kritika Chatterjee | POSH Awareness | Annual | 45 min | Pending |
| AD-1023 | Kritika Chatterjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1023 | Kritika Chatterjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1023 | Kritika Chatterjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1023 | Kritika Chatterjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1023 | Kritika Chatterjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1023 | Kritika Chatterjee | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1023 | Kritika Chatterjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1023 | Kritika Chatterjee | Customer Empathy | Annual | 60 min | Completed |
| AD-1023 | Kritika Chatterjee | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1023 | Kritika Chatterjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1023 | Kritika Chatterjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1023 | Kritika Chatterjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1023 | Kritika Chatterjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1024 | Yash Khan | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1024 | Yash Khan | POSH Awareness | Annual | 45 min | Pending |
| AD-1024 | Yash Khan | Code of Conduct | Annual | 30 min | Pending |
| AD-1024 | Yash Khan | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1024 | Yash Khan | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1024 | Yash Khan | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1024 | Yash Khan | First Aid Basics | Biennial | 90 min | Pending |
| AD-1024 | Yash Khan | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1024 | Yash Khan | Secure Code Review | Annual | 90 min | Pending |
| AD-1024 | Yash Khan | Customer Empathy | Annual | 60 min | Pending |
| AD-1024 | Yash Khan | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1024 | Yash Khan | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1024 | Yash Khan | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1024 | Yash Khan | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1024 | Yash Khan | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1025 | Aisha Pillai | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1025 | Aisha Pillai | POSH Awareness | Annual | 45 min | Pending |
| AD-1025 | Aisha Pillai | Code of Conduct | Annual | 30 min | Pending |
| AD-1025 | Aisha Pillai | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1025 | Aisha Pillai | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1025 | Aisha Pillai | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1025 | Aisha Pillai | First Aid Basics | Biennial | 90 min | Pending |
| AD-1025 | Aisha Pillai | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1025 | Aisha Pillai | Secure Code Review | Annual | 90 min | Pending |
| AD-1025 | Aisha Pillai | Customer Empathy | Annual | 60 min | Pending |
| AD-1025 | Aisha Pillai | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1025 | Aisha Pillai | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1025 | Aisha Pillai | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1025 | Aisha Pillai | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1025 | Aisha Pillai | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1026 | Rahul Bhat | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1026 | Rahul Bhat | POSH Awareness | Annual | 45 min | Completed |
| AD-1026 | Rahul Bhat | Code of Conduct | Annual | 30 min | Completed |
| AD-1026 | Rahul Bhat | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1026 | Rahul Bhat | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1026 | Rahul Bhat | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1026 | Rahul Bhat | First Aid Basics | Biennial | 90 min | Pending |
| AD-1026 | Rahul Bhat | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1026 | Rahul Bhat | Secure Code Review | Annual | 90 min | Pending |
| AD-1026 | Rahul Bhat | Customer Empathy | Annual | 60 min | Pending |
| AD-1026 | Rahul Bhat | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1026 | Rahul Bhat | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1026 | Rahul Bhat | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1026 | Rahul Bhat | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1026 | Rahul Bhat | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1027 | Raghav Saxena | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1027 | Raghav Saxena | POSH Awareness | Annual | 45 min | Completed |
| AD-1027 | Raghav Saxena | Code of Conduct | Annual | 30 min | Pending |
| AD-1027 | Raghav Saxena | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1027 | Raghav Saxena | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1027 | Raghav Saxena | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1027 | Raghav Saxena | First Aid Basics | Biennial | 90 min | Pending |
| AD-1027 | Raghav Saxena | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1027 | Raghav Saxena | Secure Code Review | Annual | 90 min | Pending |
| AD-1027 | Raghav Saxena | Customer Empathy | Annual | 60 min | Pending |
| AD-1027 | Raghav Saxena | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1027 | Raghav Saxena | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1027 | Raghav Saxena | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1027 | Raghav Saxena | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1027 | Raghav Saxena | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1028 | Rakesh Kulkarni | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1028 | Rakesh Kulkarni | POSH Awareness | Annual | 45 min | Pending |
| AD-1028 | Rakesh Kulkarni | Code of Conduct | Annual | 30 min | Completed |
| AD-1028 | Rakesh Kulkarni | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1028 | Rakesh Kulkarni | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1028 | Rakesh Kulkarni | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1028 | Rakesh Kulkarni | First Aid Basics | Biennial | 90 min | Pending |
| AD-1028 | Rakesh Kulkarni | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1028 | Rakesh Kulkarni | Secure Code Review | Annual | 90 min | Pending |
| AD-1028 | Rakesh Kulkarni | Customer Empathy | Annual | 60 min | Pending |
| AD-1028 | Rakesh Kulkarni | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1028 | Rakesh Kulkarni | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1028 | Rakesh Kulkarni | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1028 | Rakesh Kulkarni | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1028 | Rakesh Kulkarni | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1029 | Amit Reddy | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1029 | Amit Reddy | POSH Awareness | Annual | 45 min | Pending |
| AD-1029 | Amit Reddy | Code of Conduct | Annual | 30 min | Completed |
| AD-1029 | Amit Reddy | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1029 | Amit Reddy | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1029 | Amit Reddy | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1029 | Amit Reddy | First Aid Basics | Biennial | 90 min | Pending |
| AD-1029 | Amit Reddy | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1029 | Amit Reddy | Secure Code Review | Annual | 90 min | Pending |
| AD-1029 | Amit Reddy | Customer Empathy | Annual | 60 min | Pending |
| AD-1029 | Amit Reddy | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1029 | Amit Reddy | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1029 | Amit Reddy | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1029 | Amit Reddy | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1029 | Amit Reddy | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1030 | Dev Mukherjee | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1030 | Dev Mukherjee | POSH Awareness | Annual | 45 min | Pending |
| AD-1030 | Dev Mukherjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1030 | Dev Mukherjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1030 | Dev Mukherjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1030 | Dev Mukherjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1030 | Dev Mukherjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1030 | Dev Mukherjee | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1030 | Dev Mukherjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1030 | Dev Mukherjee | Customer Empathy | Annual | 60 min | Pending |
| AD-1030 | Dev Mukherjee | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1030 | Dev Mukherjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1030 | Dev Mukherjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1030 | Dev Mukherjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1030 | Dev Mukherjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1031 | Varun Saxena | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1031 | Varun Saxena | POSH Awareness | Annual | 45 min | Completed |
| AD-1031 | Varun Saxena | Code of Conduct | Annual | 30 min | Pending |
| AD-1031 | Varun Saxena | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1031 | Varun Saxena | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1031 | Varun Saxena | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1031 | Varun Saxena | First Aid Basics | Biennial | 90 min | Pending |
| AD-1031 | Varun Saxena | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1031 | Varun Saxena | Secure Code Review | Annual | 90 min | Pending |
| AD-1031 | Varun Saxena | Customer Empathy | Annual | 60 min | Pending |
| AD-1031 | Varun Saxena | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1031 | Varun Saxena | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1031 | Varun Saxena | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1031 | Varun Saxena | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1031 | Varun Saxena | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1032 | Nisha Banerjee | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1032 | Nisha Banerjee | POSH Awareness | Annual | 45 min | Completed |
| AD-1032 | Nisha Banerjee | Code of Conduct | Annual | 30 min | Completed |
| AD-1032 | Nisha Banerjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1032 | Nisha Banerjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1032 | Nisha Banerjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1032 | Nisha Banerjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1032 | Nisha Banerjee | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1032 | Nisha Banerjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1032 | Nisha Banerjee | Customer Empathy | Annual | 60 min | Completed |
| AD-1032 | Nisha Banerjee | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1032 | Nisha Banerjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1032 | Nisha Banerjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1032 | Nisha Banerjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1032 | Nisha Banerjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1033 | Aisha Reddy | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1033 | Aisha Reddy | POSH Awareness | Annual | 45 min | Pending |
| AD-1033 | Aisha Reddy | Code of Conduct | Annual | 30 min | Pending |
| AD-1033 | Aisha Reddy | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1033 | Aisha Reddy | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1033 | Aisha Reddy | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1033 | Aisha Reddy | First Aid Basics | Biennial | 90 min | Pending |
| AD-1033 | Aisha Reddy | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1033 | Aisha Reddy | Secure Code Review | Annual | 90 min | Pending |
| AD-1033 | Aisha Reddy | Customer Empathy | Annual | 60 min | Completed |
| AD-1033 | Aisha Reddy | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1033 | Aisha Reddy | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1033 | Aisha Reddy | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1033 | Aisha Reddy | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1033 | Aisha Reddy | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1034 | Anil Menon | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1034 | Anil Menon | POSH Awareness | Annual | 45 min | Pending |
| AD-1034 | Anil Menon | Code of Conduct | Annual | 30 min | Completed |
| AD-1034 | Anil Menon | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1034 | Anil Menon | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1034 | Anil Menon | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1034 | Anil Menon | First Aid Basics | Biennial | 90 min | Pending |
| AD-1034 | Anil Menon | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1034 | Anil Menon | Secure Code Review | Annual | 90 min | Pending |
| AD-1034 | Anil Menon | Customer Empathy | Annual | 60 min | Pending |
| AD-1034 | Anil Menon | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1034 | Anil Menon | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1034 | Anil Menon | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1034 | Anil Menon | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1034 | Anil Menon | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1035 | Ananya Das | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1035 | Ananya Das | POSH Awareness | Annual | 45 min | Pending |
| AD-1035 | Ananya Das | Code of Conduct | Annual | 30 min | Pending |
| AD-1035 | Ananya Das | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1035 | Ananya Das | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1035 | Ananya Das | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1035 | Ananya Das | First Aid Basics | Biennial | 90 min | Pending |
| AD-1035 | Ananya Das | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1035 | Ananya Das | Secure Code Review | Annual | 90 min | Pending |
| AD-1035 | Ananya Das | Customer Empathy | Annual | 60 min | Pending |
| AD-1035 | Ananya Das | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1035 | Ananya Das | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1035 | Ananya Das | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1035 | Ananya Das | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1035 | Ananya Das | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1036 | Mohit Joshi | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1036 | Mohit Joshi | POSH Awareness | Annual | 45 min | Pending |
| AD-1036 | Mohit Joshi | Code of Conduct | Annual | 30 min | Pending |
| AD-1036 | Mohit Joshi | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1036 | Mohit Joshi | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1036 | Mohit Joshi | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1036 | Mohit Joshi | First Aid Basics | Biennial | 90 min | Pending |
| AD-1036 | Mohit Joshi | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1036 | Mohit Joshi | Secure Code Review | Annual | 90 min | Pending |
| AD-1036 | Mohit Joshi | Customer Empathy | Annual | 60 min | Pending |
| AD-1036 | Mohit Joshi | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1036 | Mohit Joshi | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1036 | Mohit Joshi | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1036 | Mohit Joshi | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1036 | Mohit Joshi | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1037 | Kritika Rao | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1037 | Kritika Rao | POSH Awareness | Annual | 45 min | Completed |
| AD-1037 | Kritika Rao | Code of Conduct | Annual | 30 min | Pending |
| AD-1037 | Kritika Rao | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1037 | Kritika Rao | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1037 | Kritika Rao | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1037 | Kritika Rao | First Aid Basics | Biennial | 90 min | Pending |
| AD-1037 | Kritika Rao | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1037 | Kritika Rao | Secure Code Review | Annual | 90 min | Pending |
| AD-1037 | Kritika Rao | Customer Empathy | Annual | 60 min | Completed |
| AD-1037 | Kritika Rao | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1037 | Kritika Rao | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1037 | Kritika Rao | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1037 | Kritika Rao | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1037 | Kritika Rao | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1038 | Neha Qureshi | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1038 | Neha Qureshi | POSH Awareness | Annual | 45 min | Pending |
| AD-1038 | Neha Qureshi | Code of Conduct | Annual | 30 min | Completed |
| AD-1038 | Neha Qureshi | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1038 | Neha Qureshi | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1038 | Neha Qureshi | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1038 | Neha Qureshi | First Aid Basics | Biennial | 90 min | Pending |
| AD-1038 | Neha Qureshi | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1038 | Neha Qureshi | Secure Code Review | Annual | 90 min | Pending |
| AD-1038 | Neha Qureshi | Customer Empathy | Annual | 60 min | Pending |
| AD-1038 | Neha Qureshi | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1038 | Neha Qureshi | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1038 | Neha Qureshi | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1038 | Neha Qureshi | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1038 | Neha Qureshi | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1039 | Rahul Gupta | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1039 | Rahul Gupta | POSH Awareness | Annual | 45 min | Completed |
| AD-1039 | Rahul Gupta | Code of Conduct | Annual | 30 min | Pending |
| AD-1039 | Rahul Gupta | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1039 | Rahul Gupta | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1039 | Rahul Gupta | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1039 | Rahul Gupta | First Aid Basics | Biennial | 90 min | Pending |
| AD-1039 | Rahul Gupta | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1039 | Rahul Gupta | Secure Code Review | Annual | 90 min | Pending |
| AD-1039 | Rahul Gupta | Customer Empathy | Annual | 60 min | Pending |
| AD-1039 | Rahul Gupta | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1039 | Rahul Gupta | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1039 | Rahul Gupta | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1039 | Rahul Gupta | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1039 | Rahul Gupta | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1040 | Raghav Krishnan | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1040 | Raghav Krishnan | POSH Awareness | Annual | 45 min | Pending |
| AD-1040 | Raghav Krishnan | Code of Conduct | Annual | 30 min | Pending |
| AD-1040 | Raghav Krishnan | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1040 | Raghav Krishnan | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1040 | Raghav Krishnan | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1040 | Raghav Krishnan | First Aid Basics | Biennial | 90 min | Pending |
| AD-1040 | Raghav Krishnan | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1040 | Raghav Krishnan | Secure Code Review | Annual | 90 min | Pending |
| AD-1040 | Raghav Krishnan | Customer Empathy | Annual | 60 min | Pending |
| AD-1040 | Raghav Krishnan | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1040 | Raghav Krishnan | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1040 | Raghav Krishnan | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1040 | Raghav Krishnan | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1040 | Raghav Krishnan | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1041 | Ananya Rao | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1041 | Ananya Rao | POSH Awareness | Annual | 45 min | Pending |
| AD-1041 | Ananya Rao | Code of Conduct | Annual | 30 min | Completed |
| AD-1041 | Ananya Rao | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1041 | Ananya Rao | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1041 | Ananya Rao | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1041 | Ananya Rao | First Aid Basics | Biennial | 90 min | Pending |
| AD-1041 | Ananya Rao | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1041 | Ananya Rao | Secure Code Review | Annual | 90 min | Pending |
| AD-1041 | Ananya Rao | Customer Empathy | Annual | 60 min | Pending |
| AD-1041 | Ananya Rao | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1041 | Ananya Rao | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1041 | Ananya Rao | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1041 | Ananya Rao | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1041 | Ananya Rao | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1042 | Dev Patel | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1042 | Dev Patel | POSH Awareness | Annual | 45 min | Pending |
| AD-1042 | Dev Patel | Code of Conduct | Annual | 30 min | Completed |
| AD-1042 | Dev Patel | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1042 | Dev Patel | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1042 | Dev Patel | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1042 | Dev Patel | First Aid Basics | Biennial | 90 min | Pending |
| AD-1042 | Dev Patel | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1042 | Dev Patel | Secure Code Review | Annual | 90 min | Pending |
| AD-1042 | Dev Patel | Customer Empathy | Annual | 60 min | Pending |
| AD-1042 | Dev Patel | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1042 | Dev Patel | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1042 | Dev Patel | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1042 | Dev Patel | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1042 | Dev Patel | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1043 | Tanmay Mehta | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1043 | Tanmay Mehta | POSH Awareness | Annual | 45 min | Completed |
| AD-1043 | Tanmay Mehta | Code of Conduct | Annual | 30 min | Pending |
| AD-1043 | Tanmay Mehta | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1043 | Tanmay Mehta | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1043 | Tanmay Mehta | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1043 | Tanmay Mehta | First Aid Basics | Biennial | 90 min | Pending |
| AD-1043 | Tanmay Mehta | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1043 | Tanmay Mehta | Secure Code Review | Annual | 90 min | Pending |
| AD-1043 | Tanmay Mehta | Customer Empathy | Annual | 60 min | Completed |
| AD-1043 | Tanmay Mehta | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1043 | Tanmay Mehta | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1043 | Tanmay Mehta | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1043 | Tanmay Mehta | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1043 | Tanmay Mehta | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1044 | Nandini Krishnan | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1044 | Nandini Krishnan | POSH Awareness | Annual | 45 min | Completed |
| AD-1044 | Nandini Krishnan | Code of Conduct | Annual | 30 min | Completed |
| AD-1044 | Nandini Krishnan | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1044 | Nandini Krishnan | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1044 | Nandini Krishnan | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1044 | Nandini Krishnan | First Aid Basics | Biennial | 90 min | Pending |
| AD-1044 | Nandini Krishnan | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1044 | Nandini Krishnan | Secure Code Review | Annual | 90 min | Pending |
| AD-1044 | Nandini Krishnan | Customer Empathy | Annual | 60 min | Pending |
| AD-1044 | Nandini Krishnan | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1044 | Nandini Krishnan | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1044 | Nandini Krishnan | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1044 | Nandini Krishnan | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1044 | Nandini Krishnan | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1045 | Ananya Pillai | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1045 | Ananya Pillai | POSH Awareness | Annual | 45 min | Pending |
| AD-1045 | Ananya Pillai | Code of Conduct | Annual | 30 min | Pending |
| AD-1045 | Ananya Pillai | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1045 | Ananya Pillai | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1045 | Ananya Pillai | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1045 | Ananya Pillai | First Aid Basics | Biennial | 90 min | Pending |
| AD-1045 | Ananya Pillai | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1045 | Ananya Pillai | Secure Code Review | Annual | 90 min | Pending |
| AD-1045 | Ananya Pillai | Customer Empathy | Annual | 60 min | Completed |
| AD-1045 | Ananya Pillai | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1045 | Ananya Pillai | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1045 | Ananya Pillai | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1045 | Ananya Pillai | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1045 | Ananya Pillai | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1046 | Neha Malhotra | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1046 | Neha Malhotra | POSH Awareness | Annual | 45 min | Pending |
| AD-1046 | Neha Malhotra | Code of Conduct | Annual | 30 min | Completed |
| AD-1046 | Neha Malhotra | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1046 | Neha Malhotra | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1046 | Neha Malhotra | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1046 | Neha Malhotra | First Aid Basics | Biennial | 90 min | Pending |
| AD-1046 | Neha Malhotra | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1046 | Neha Malhotra | Secure Code Review | Annual | 90 min | Pending |
| AD-1046 | Neha Malhotra | Customer Empathy | Annual | 60 min | Pending |
| AD-1046 | Neha Malhotra | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1046 | Neha Malhotra | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1046 | Neha Malhotra | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1046 | Neha Malhotra | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1046 | Neha Malhotra | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1047 | Vishal Chopra | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1047 | Vishal Chopra | POSH Awareness | Annual | 45 min | Completed |
| AD-1047 | Vishal Chopra | Code of Conduct | Annual | 30 min | Pending |
| AD-1047 | Vishal Chopra | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1047 | Vishal Chopra | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1047 | Vishal Chopra | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1047 | Vishal Chopra | First Aid Basics | Biennial | 90 min | Pending |
| AD-1047 | Vishal Chopra | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1047 | Vishal Chopra | Secure Code Review | Annual | 90 min | Pending |
| AD-1047 | Vishal Chopra | Customer Empathy | Annual | 60 min | Pending |
| AD-1047 | Vishal Chopra | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1047 | Vishal Chopra | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1047 | Vishal Chopra | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1047 | Vishal Chopra | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1047 | Vishal Chopra | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1048 | Mohit Naidu | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1048 | Mohit Naidu | POSH Awareness | Annual | 45 min | Pending |
| AD-1048 | Mohit Naidu | Code of Conduct | Annual | 30 min | Pending |
| AD-1048 | Mohit Naidu | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1048 | Mohit Naidu | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1048 | Mohit Naidu | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1048 | Mohit Naidu | First Aid Basics | Biennial | 90 min | Pending |
| AD-1048 | Mohit Naidu | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1048 | Mohit Naidu | Secure Code Review | Annual | 90 min | Pending |
| AD-1048 | Mohit Naidu | Customer Empathy | Annual | 60 min | Completed |
| AD-1048 | Mohit Naidu | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1048 | Mohit Naidu | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1048 | Mohit Naidu | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1048 | Mohit Naidu | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1048 | Mohit Naidu | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1049 | Vivek Raghavan | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1049 | Vivek Raghavan | POSH Awareness | Annual | 45 min | Completed |
| AD-1049 | Vivek Raghavan | Code of Conduct | Annual | 30 min | Pending |
| AD-1049 | Vivek Raghavan | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1049 | Vivek Raghavan | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1049 | Vivek Raghavan | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1049 | Vivek Raghavan | First Aid Basics | Biennial | 90 min | Pending |
| AD-1049 | Vivek Raghavan | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1049 | Vivek Raghavan | Secure Code Review | Annual | 90 min | Pending |
| AD-1049 | Vivek Raghavan | Customer Empathy | Annual | 60 min | Completed |
| AD-1049 | Vivek Raghavan | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1049 | Vivek Raghavan | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1049 | Vivek Raghavan | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1049 | Vivek Raghavan | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1049 | Vivek Raghavan | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1050 | Varun Chatterjee | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1050 | Varun Chatterjee | POSH Awareness | Annual | 45 min | Completed |
| AD-1050 | Varun Chatterjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1050 | Varun Chatterjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1050 | Varun Chatterjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1050 | Varun Chatterjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1050 | Varun Chatterjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1050 | Varun Chatterjee | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1050 | Varun Chatterjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1050 | Varun Chatterjee | Customer Empathy | Annual | 60 min | Completed |
| AD-1050 | Varun Chatterjee | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1050 | Varun Chatterjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1050 | Varun Chatterjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1050 | Varun Chatterjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1050 | Varun Chatterjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1051 | Ritu Das | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1051 | Ritu Das | POSH Awareness | Annual | 45 min | Pending |
| AD-1051 | Ritu Das | Code of Conduct | Annual | 30 min | Pending |
| AD-1051 | Ritu Das | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1051 | Ritu Das | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1051 | Ritu Das | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1051 | Ritu Das | First Aid Basics | Biennial | 90 min | Pending |
| AD-1051 | Ritu Das | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1051 | Ritu Das | Secure Code Review | Annual | 90 min | Pending |
| AD-1051 | Ritu Das | Customer Empathy | Annual | 60 min | Completed |
| AD-1051 | Ritu Das | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1051 | Ritu Das | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1051 | Ritu Das | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1051 | Ritu Das | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1051 | Ritu Das | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1052 | Payal Das | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1052 | Payal Das | POSH Awareness | Annual | 45 min | Pending |
| AD-1052 | Payal Das | Code of Conduct | Annual | 30 min | Pending |
| AD-1052 | Payal Das | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1052 | Payal Das | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1052 | Payal Das | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1052 | Payal Das | First Aid Basics | Biennial | 90 min | Pending |
| AD-1052 | Payal Das | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1052 | Payal Das | Secure Code Review | Annual | 90 min | Pending |
| AD-1052 | Payal Das | Customer Empathy | Annual | 60 min | Completed |
| AD-1052 | Payal Das | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1052 | Payal Das | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1052 | Payal Das | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1052 | Payal Das | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1052 | Payal Das | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1053 | Sneha Chatterjee | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1053 | Sneha Chatterjee | POSH Awareness | Annual | 45 min | Completed |
| AD-1053 | Sneha Chatterjee | Code of Conduct | Annual | 30 min | Completed |
| AD-1053 | Sneha Chatterjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1053 | Sneha Chatterjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1053 | Sneha Chatterjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1053 | Sneha Chatterjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1053 | Sneha Chatterjee | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1053 | Sneha Chatterjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1053 | Sneha Chatterjee | Customer Empathy | Annual | 60 min | Pending |
| AD-1053 | Sneha Chatterjee | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1053 | Sneha Chatterjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1053 | Sneha Chatterjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1053 | Sneha Chatterjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1053 | Sneha Chatterjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1054 | Kabir Malhotra | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1054 | Kabir Malhotra | POSH Awareness | Annual | 45 min | Completed |
| AD-1054 | Kabir Malhotra | Code of Conduct | Annual | 30 min | Completed |
| AD-1054 | Kabir Malhotra | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1054 | Kabir Malhotra | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1054 | Kabir Malhotra | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1054 | Kabir Malhotra | First Aid Basics | Biennial | 90 min | Pending |
| AD-1054 | Kabir Malhotra | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1054 | Kabir Malhotra | Secure Code Review | Annual | 90 min | Pending |
| AD-1054 | Kabir Malhotra | Customer Empathy | Annual | 60 min | Completed |
| AD-1054 | Kabir Malhotra | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1054 | Kabir Malhotra | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1054 | Kabir Malhotra | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1054 | Kabir Malhotra | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1054 | Kabir Malhotra | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1055 | Raghav Chatterjee | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1055 | Raghav Chatterjee | POSH Awareness | Annual | 45 min | Completed |
| AD-1055 | Raghav Chatterjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1055 | Raghav Chatterjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1055 | Raghav Chatterjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1055 | Raghav Chatterjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1055 | Raghav Chatterjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1055 | Raghav Chatterjee | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1055 | Raghav Chatterjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1055 | Raghav Chatterjee | Customer Empathy | Annual | 60 min | Completed |
| AD-1055 | Raghav Chatterjee | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1055 | Raghav Chatterjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1055 | Raghav Chatterjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1055 | Raghav Chatterjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1055 | Raghav Chatterjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1056 | Lakshmi Singh | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1056 | Lakshmi Singh | POSH Awareness | Annual | 45 min | Pending |
| AD-1056 | Lakshmi Singh | Code of Conduct | Annual | 30 min | Pending |
| AD-1056 | Lakshmi Singh | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1056 | Lakshmi Singh | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1056 | Lakshmi Singh | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1056 | Lakshmi Singh | First Aid Basics | Biennial | 90 min | Pending |
| AD-1056 | Lakshmi Singh | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1056 | Lakshmi Singh | Secure Code Review | Annual | 90 min | Pending |
| AD-1056 | Lakshmi Singh | Customer Empathy | Annual | 60 min | Completed |
| AD-1056 | Lakshmi Singh | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1056 | Lakshmi Singh | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1056 | Lakshmi Singh | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1056 | Lakshmi Singh | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1056 | Lakshmi Singh | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1057 | Gaurav Das | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1057 | Gaurav Das | POSH Awareness | Annual | 45 min | Completed |
| AD-1057 | Gaurav Das | Code of Conduct | Annual | 30 min | Pending |
| AD-1057 | Gaurav Das | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1057 | Gaurav Das | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1057 | Gaurav Das | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1057 | Gaurav Das | First Aid Basics | Biennial | 90 min | Pending |
| AD-1057 | Gaurav Das | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1057 | Gaurav Das | Secure Code Review | Annual | 90 min | Pending |
| AD-1057 | Gaurav Das | Customer Empathy | Annual | 60 min | Pending |
| AD-1057 | Gaurav Das | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1057 | Gaurav Das | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1057 | Gaurav Das | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1057 | Gaurav Das | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1057 | Gaurav Das | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1058 | Meera Chatterjee | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1058 | Meera Chatterjee | POSH Awareness | Annual | 45 min | Pending |
| AD-1058 | Meera Chatterjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1058 | Meera Chatterjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1058 | Meera Chatterjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1058 | Meera Chatterjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1058 | Meera Chatterjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1058 | Meera Chatterjee | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1058 | Meera Chatterjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1058 | Meera Chatterjee | Customer Empathy | Annual | 60 min | Pending |
| AD-1058 | Meera Chatterjee | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1058 | Meera Chatterjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1058 | Meera Chatterjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1058 | Meera Chatterjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1058 | Meera Chatterjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1059 | Abhishek Qureshi | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1059 | Abhishek Qureshi | POSH Awareness | Annual | 45 min | Pending |
| AD-1059 | Abhishek Qureshi | Code of Conduct | Annual | 30 min | Pending |
| AD-1059 | Abhishek Qureshi | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1059 | Abhishek Qureshi | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1059 | Abhishek Qureshi | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1059 | Abhishek Qureshi | First Aid Basics | Biennial | 90 min | Pending |
| AD-1059 | Abhishek Qureshi | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1059 | Abhishek Qureshi | Secure Code Review | Annual | 90 min | Pending |
| AD-1059 | Abhishek Qureshi | Customer Empathy | Annual | 60 min | Pending |
| AD-1059 | Abhishek Qureshi | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1059 | Abhishek Qureshi | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1059 | Abhishek Qureshi | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1059 | Abhishek Qureshi | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1059 | Abhishek Qureshi | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1060 | Payal Khan | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1060 | Payal Khan | POSH Awareness | Annual | 45 min | Pending |
| AD-1060 | Payal Khan | Code of Conduct | Annual | 30 min | Pending |
| AD-1060 | Payal Khan | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1060 | Payal Khan | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1060 | Payal Khan | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1060 | Payal Khan | First Aid Basics | Biennial | 90 min | Pending |
| AD-1060 | Payal Khan | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1060 | Payal Khan | Secure Code Review | Annual | 90 min | Pending |
| AD-1060 | Payal Khan | Customer Empathy | Annual | 60 min | Pending |
| AD-1060 | Payal Khan | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1060 | Payal Khan | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1060 | Payal Khan | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1060 | Payal Khan | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1060 | Payal Khan | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1061 | Nisha Mehta | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1061 | Nisha Mehta | POSH Awareness | Annual | 45 min | Completed |
| AD-1061 | Nisha Mehta | Code of Conduct | Annual | 30 min | Pending |
| AD-1061 | Nisha Mehta | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1061 | Nisha Mehta | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1061 | Nisha Mehta | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1061 | Nisha Mehta | First Aid Basics | Biennial | 90 min | Pending |
| AD-1061 | Nisha Mehta | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1061 | Nisha Mehta | Secure Code Review | Annual | 90 min | Pending |
| AD-1061 | Nisha Mehta | Customer Empathy | Annual | 60 min | Pending |
| AD-1061 | Nisha Mehta | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1061 | Nisha Mehta | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1061 | Nisha Mehta | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1061 | Nisha Mehta | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1061 | Nisha Mehta | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1062 | Sandeep Menon | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1062 | Sandeep Menon | POSH Awareness | Annual | 45 min | Pending |
| AD-1062 | Sandeep Menon | Code of Conduct | Annual | 30 min | Completed |
| AD-1062 | Sandeep Menon | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1062 | Sandeep Menon | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1062 | Sandeep Menon | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1062 | Sandeep Menon | First Aid Basics | Biennial | 90 min | Pending |
| AD-1062 | Sandeep Menon | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1062 | Sandeep Menon | Secure Code Review | Annual | 90 min | Pending |
| AD-1062 | Sandeep Menon | Customer Empathy | Annual | 60 min | Pending |
| AD-1062 | Sandeep Menon | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1062 | Sandeep Menon | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1062 | Sandeep Menon | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1062 | Sandeep Menon | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1062 | Sandeep Menon | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1063 | Kavita Chopra | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1063 | Kavita Chopra | POSH Awareness | Annual | 45 min | Completed |
| AD-1063 | Kavita Chopra | Code of Conduct | Annual | 30 min | Pending |
| AD-1063 | Kavita Chopra | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1063 | Kavita Chopra | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1063 | Kavita Chopra | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1063 | Kavita Chopra | First Aid Basics | Biennial | 90 min | Pending |
| AD-1063 | Kavita Chopra | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1063 | Kavita Chopra | Secure Code Review | Annual | 90 min | Pending |
| AD-1063 | Kavita Chopra | Customer Empathy | Annual | 60 min | Pending |
| AD-1063 | Kavita Chopra | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1063 | Kavita Chopra | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1063 | Kavita Chopra | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1063 | Kavita Chopra | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1063 | Kavita Chopra | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1064 | Sanya Singh | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1064 | Sanya Singh | POSH Awareness | Annual | 45 min | Completed |
| AD-1064 | Sanya Singh | Code of Conduct | Annual | 30 min | Pending |
| AD-1064 | Sanya Singh | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1064 | Sanya Singh | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1064 | Sanya Singh | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1064 | Sanya Singh | First Aid Basics | Biennial | 90 min | Pending |
| AD-1064 | Sanya Singh | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1064 | Sanya Singh | Secure Code Review | Annual | 90 min | Pending |
| AD-1064 | Sanya Singh | Customer Empathy | Annual | 60 min | Completed |
| AD-1064 | Sanya Singh | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1064 | Sanya Singh | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1064 | Sanya Singh | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1064 | Sanya Singh | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1064 | Sanya Singh | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1065 | Sameer Raghavan | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1065 | Sameer Raghavan | POSH Awareness | Annual | 45 min | Completed |
| AD-1065 | Sameer Raghavan | Code of Conduct | Annual | 30 min | Pending |
| AD-1065 | Sameer Raghavan | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1065 | Sameer Raghavan | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1065 | Sameer Raghavan | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1065 | Sameer Raghavan | First Aid Basics | Biennial | 90 min | Pending |
| AD-1065 | Sameer Raghavan | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1065 | Sameer Raghavan | Secure Code Review | Annual | 90 min | Pending |
| AD-1065 | Sameer Raghavan | Customer Empathy | Annual | 60 min | Pending |
| AD-1065 | Sameer Raghavan | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1065 | Sameer Raghavan | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1065 | Sameer Raghavan | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1065 | Sameer Raghavan | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1065 | Sameer Raghavan | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1066 | Kritika Singh | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1066 | Kritika Singh | POSH Awareness | Annual | 45 min | Pending |
| AD-1066 | Kritika Singh | Code of Conduct | Annual | 30 min | Completed |
| AD-1066 | Kritika Singh | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1066 | Kritika Singh | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1066 | Kritika Singh | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1066 | Kritika Singh | First Aid Basics | Biennial | 90 min | Pending |
| AD-1066 | Kritika Singh | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1066 | Kritika Singh | Secure Code Review | Annual | 90 min | Pending |
| AD-1066 | Kritika Singh | Customer Empathy | Annual | 60 min | Pending |
| AD-1066 | Kritika Singh | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1066 | Kritika Singh | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1066 | Kritika Singh | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1066 | Kritika Singh | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1066 | Kritika Singh | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1067 | Yash Nair | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1067 | Yash Nair | POSH Awareness | Annual | 45 min | Pending |
| AD-1067 | Yash Nair | Code of Conduct | Annual | 30 min | Pending |
| AD-1067 | Yash Nair | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1067 | Yash Nair | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1067 | Yash Nair | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1067 | Yash Nair | First Aid Basics | Biennial | 90 min | Pending |
| AD-1067 | Yash Nair | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1067 | Yash Nair | Secure Code Review | Annual | 90 min | Pending |
| AD-1067 | Yash Nair | Customer Empathy | Annual | 60 min | Pending |
| AD-1067 | Yash Nair | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1067 | Yash Nair | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1067 | Yash Nair | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1067 | Yash Nair | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1067 | Yash Nair | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1068 | Kavya Qureshi | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1068 | Kavya Qureshi | POSH Awareness | Annual | 45 min | Completed |
| AD-1068 | Kavya Qureshi | Code of Conduct | Annual | 30 min | Pending |
| AD-1068 | Kavya Qureshi | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1068 | Kavya Qureshi | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1068 | Kavya Qureshi | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1068 | Kavya Qureshi | First Aid Basics | Biennial | 90 min | Pending |
| AD-1068 | Kavya Qureshi | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1068 | Kavya Qureshi | Secure Code Review | Annual | 90 min | Pending |
| AD-1068 | Kavya Qureshi | Customer Empathy | Annual | 60 min | Pending |
| AD-1068 | Kavya Qureshi | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1068 | Kavya Qureshi | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1068 | Kavya Qureshi | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1068 | Kavya Qureshi | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1068 | Kavya Qureshi | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1069 | Varun Patel | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1069 | Varun Patel | POSH Awareness | Annual | 45 min | Pending |
| AD-1069 | Varun Patel | Code of Conduct | Annual | 30 min | Completed |
| AD-1069 | Varun Patel | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1069 | Varun Patel | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1069 | Varun Patel | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1069 | Varun Patel | First Aid Basics | Biennial | 90 min | Pending |
| AD-1069 | Varun Patel | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1069 | Varun Patel | Secure Code Review | Annual | 90 min | Pending |
| AD-1069 | Varun Patel | Customer Empathy | Annual | 60 min | Pending |
| AD-1069 | Varun Patel | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1069 | Varun Patel | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1069 | Varun Patel | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1069 | Varun Patel | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1069 | Varun Patel | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1070 | Sonal Mukherjee | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1070 | Sonal Mukherjee | POSH Awareness | Annual | 45 min | Completed |
| AD-1070 | Sonal Mukherjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1070 | Sonal Mukherjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1070 | Sonal Mukherjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1070 | Sonal Mukherjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1070 | Sonal Mukherjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1070 | Sonal Mukherjee | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1070 | Sonal Mukherjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1070 | Sonal Mukherjee | Customer Empathy | Annual | 60 min | Pending |
| AD-1070 | Sonal Mukherjee | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1070 | Sonal Mukherjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1070 | Sonal Mukherjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1070 | Sonal Mukherjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1070 | Sonal Mukherjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1071 | Pooja Singh | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1071 | Pooja Singh | POSH Awareness | Annual | 45 min | Completed |
| AD-1071 | Pooja Singh | Code of Conduct | Annual | 30 min | Completed |
| AD-1071 | Pooja Singh | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1071 | Pooja Singh | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1071 | Pooja Singh | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1071 | Pooja Singh | First Aid Basics | Biennial | 90 min | Pending |
| AD-1071 | Pooja Singh | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1071 | Pooja Singh | Secure Code Review | Annual | 90 min | Pending |
| AD-1071 | Pooja Singh | Customer Empathy | Annual | 60 min | Pending |
| AD-1071 | Pooja Singh | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1071 | Pooja Singh | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1071 | Pooja Singh | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1071 | Pooja Singh | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1071 | Pooja Singh | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1072 | Vikram Rao | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1072 | Vikram Rao | POSH Awareness | Annual | 45 min | Pending |
| AD-1072 | Vikram Rao | Code of Conduct | Annual | 30 min | Pending |
| AD-1072 | Vikram Rao | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1072 | Vikram Rao | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1072 | Vikram Rao | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1072 | Vikram Rao | First Aid Basics | Biennial | 90 min | Pending |
| AD-1072 | Vikram Rao | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1072 | Vikram Rao | Secure Code Review | Annual | 90 min | Pending |
| AD-1072 | Vikram Rao | Customer Empathy | Annual | 60 min | Pending |
| AD-1072 | Vikram Rao | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1072 | Vikram Rao | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1072 | Vikram Rao | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1072 | Vikram Rao | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1072 | Vikram Rao | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1073 | Arjun Gupta | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1073 | Arjun Gupta | POSH Awareness | Annual | 45 min | Completed |
| AD-1073 | Arjun Gupta | Code of Conduct | Annual | 30 min | Pending |
| AD-1073 | Arjun Gupta | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1073 | Arjun Gupta | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1073 | Arjun Gupta | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1073 | Arjun Gupta | First Aid Basics | Biennial | 90 min | Pending |
| AD-1073 | Arjun Gupta | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1073 | Arjun Gupta | Secure Code Review | Annual | 90 min | Pending |
| AD-1073 | Arjun Gupta | Customer Empathy | Annual | 60 min | Completed |
| AD-1073 | Arjun Gupta | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1073 | Arjun Gupta | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1073 | Arjun Gupta | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1073 | Arjun Gupta | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1073 | Arjun Gupta | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1074 | Anil Bhat | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1074 | Anil Bhat | POSH Awareness | Annual | 45 min | Completed |
| AD-1074 | Anil Bhat | Code of Conduct | Annual | 30 min | Pending |
| AD-1074 | Anil Bhat | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1074 | Anil Bhat | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1074 | Anil Bhat | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1074 | Anil Bhat | First Aid Basics | Biennial | 90 min | Pending |
| AD-1074 | Anil Bhat | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1074 | Anil Bhat | Secure Code Review | Annual | 90 min | Pending |
| AD-1074 | Anil Bhat | Customer Empathy | Annual | 60 min | Completed |
| AD-1074 | Anil Bhat | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1074 | Anil Bhat | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1074 | Anil Bhat | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1074 | Anil Bhat | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1074 | Anil Bhat | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1075 | Ritu Mukherjee | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1075 | Ritu Mukherjee | POSH Awareness | Annual | 45 min | Completed |
| AD-1075 | Ritu Mukherjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1075 | Ritu Mukherjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1075 | Ritu Mukherjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1075 | Ritu Mukherjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1075 | Ritu Mukherjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1075 | Ritu Mukherjee | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1075 | Ritu Mukherjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1075 | Ritu Mukherjee | Customer Empathy | Annual | 60 min | Pending |
| AD-1075 | Ritu Mukherjee | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1075 | Ritu Mukherjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1075 | Ritu Mukherjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1075 | Ritu Mukherjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1075 | Ritu Mukherjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1076 | Rohit Rao | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1076 | Rohit Rao | POSH Awareness | Annual | 45 min | Pending |
| AD-1076 | Rohit Rao | Code of Conduct | Annual | 30 min | Pending |
| AD-1076 | Rohit Rao | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1076 | Rohit Rao | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1076 | Rohit Rao | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1076 | Rohit Rao | First Aid Basics | Biennial | 90 min | Pending |
| AD-1076 | Rohit Rao | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1076 | Rohit Rao | Secure Code Review | Annual | 90 min | Pending |
| AD-1076 | Rohit Rao | Customer Empathy | Annual | 60 min | Pending |
| AD-1076 | Rohit Rao | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1076 | Rohit Rao | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1076 | Rohit Rao | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1076 | Rohit Rao | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1076 | Rohit Rao | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1077 | Sonal Reddy | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1077 | Sonal Reddy | POSH Awareness | Annual | 45 min | Pending |
| AD-1077 | Sonal Reddy | Code of Conduct | Annual | 30 min | Pending |
| AD-1077 | Sonal Reddy | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1077 | Sonal Reddy | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1077 | Sonal Reddy | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1077 | Sonal Reddy | First Aid Basics | Biennial | 90 min | Pending |
| AD-1077 | Sonal Reddy | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1077 | Sonal Reddy | Secure Code Review | Annual | 90 min | Pending |
| AD-1077 | Sonal Reddy | Customer Empathy | Annual | 60 min | Completed |
| AD-1077 | Sonal Reddy | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1077 | Sonal Reddy | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1077 | Sonal Reddy | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1077 | Sonal Reddy | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1077 | Sonal Reddy | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1078 | Payal Banerjee | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1078 | Payal Banerjee | POSH Awareness | Annual | 45 min | Pending |
| AD-1078 | Payal Banerjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1078 | Payal Banerjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1078 | Payal Banerjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1078 | Payal Banerjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1078 | Payal Banerjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1078 | Payal Banerjee | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1078 | Payal Banerjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1078 | Payal Banerjee | Customer Empathy | Annual | 60 min | Completed |
| AD-1078 | Payal Banerjee | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1078 | Payal Banerjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1078 | Payal Banerjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1078 | Payal Banerjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1078 | Payal Banerjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1079 | Bhavna Singh | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1079 | Bhavna Singh | POSH Awareness | Annual | 45 min | Pending |
| AD-1079 | Bhavna Singh | Code of Conduct | Annual | 30 min | Pending |
| AD-1079 | Bhavna Singh | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1079 | Bhavna Singh | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1079 | Bhavna Singh | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1079 | Bhavna Singh | First Aid Basics | Biennial | 90 min | Pending |
| AD-1079 | Bhavna Singh | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1079 | Bhavna Singh | Secure Code Review | Annual | 90 min | Pending |
| AD-1079 | Bhavna Singh | Customer Empathy | Annual | 60 min | Completed |
| AD-1079 | Bhavna Singh | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1079 | Bhavna Singh | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1079 | Bhavna Singh | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1079 | Bhavna Singh | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1079 | Bhavna Singh | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1080 | Tara Pillai | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1080 | Tara Pillai | POSH Awareness | Annual | 45 min | Completed |
| AD-1080 | Tara Pillai | Code of Conduct | Annual | 30 min | Pending |
| AD-1080 | Tara Pillai | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1080 | Tara Pillai | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1080 | Tara Pillai | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1080 | Tara Pillai | First Aid Basics | Biennial | 90 min | Pending |
| AD-1080 | Tara Pillai | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1080 | Tara Pillai | Secure Code Review | Annual | 90 min | Pending |
| AD-1080 | Tara Pillai | Customer Empathy | Annual | 60 min | Pending |
| AD-1080 | Tara Pillai | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1080 | Tara Pillai | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1080 | Tara Pillai | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1080 | Tara Pillai | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1080 | Tara Pillai | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1081 | Meera Reddy | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1081 | Meera Reddy | POSH Awareness | Annual | 45 min | Completed |
| AD-1081 | Meera Reddy | Code of Conduct | Annual | 30 min | Completed |
| AD-1081 | Meera Reddy | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1081 | Meera Reddy | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1081 | Meera Reddy | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1081 | Meera Reddy | First Aid Basics | Biennial | 90 min | Pending |
| AD-1081 | Meera Reddy | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1081 | Meera Reddy | Secure Code Review | Annual | 90 min | Pending |
| AD-1081 | Meera Reddy | Customer Empathy | Annual | 60 min | Pending |
| AD-1081 | Meera Reddy | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1081 | Meera Reddy | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1081 | Meera Reddy | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1081 | Meera Reddy | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1081 | Meera Reddy | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1082 | Aarav Kulkarni | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1082 | Aarav Kulkarni | POSH Awareness | Annual | 45 min | Pending |
| AD-1082 | Aarav Kulkarni | Code of Conduct | Annual | 30 min | Completed |
| AD-1082 | Aarav Kulkarni | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1082 | Aarav Kulkarni | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1082 | Aarav Kulkarni | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1082 | Aarav Kulkarni | First Aid Basics | Biennial | 90 min | Pending |
| AD-1082 | Aarav Kulkarni | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1082 | Aarav Kulkarni | Secure Code Review | Annual | 90 min | Pending |
| AD-1082 | Aarav Kulkarni | Customer Empathy | Annual | 60 min | Pending |
| AD-1082 | Aarav Kulkarni | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1082 | Aarav Kulkarni | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1082 | Aarav Kulkarni | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1082 | Aarav Kulkarni | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1082 | Aarav Kulkarni | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1083 | Varun Khan | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1083 | Varun Khan | POSH Awareness | Annual | 45 min | Pending |
| AD-1083 | Varun Khan | Code of Conduct | Annual | 30 min | Pending |
| AD-1083 | Varun Khan | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1083 | Varun Khan | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1083 | Varun Khan | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1083 | Varun Khan | First Aid Basics | Biennial | 90 min | Pending |
| AD-1083 | Varun Khan | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1083 | Varun Khan | Secure Code Review | Annual | 90 min | Pending |
| AD-1083 | Varun Khan | Customer Empathy | Annual | 60 min | Pending |
| AD-1083 | Varun Khan | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1083 | Varun Khan | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1083 | Varun Khan | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1083 | Varun Khan | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1083 | Varun Khan | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1084 | Sameer Bhat | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1084 | Sameer Bhat | POSH Awareness | Annual | 45 min | Pending |
| AD-1084 | Sameer Bhat | Code of Conduct | Annual | 30 min | Completed |
| AD-1084 | Sameer Bhat | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1084 | Sameer Bhat | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1084 | Sameer Bhat | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1084 | Sameer Bhat | First Aid Basics | Biennial | 90 min | Pending |
| AD-1084 | Sameer Bhat | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1084 | Sameer Bhat | Secure Code Review | Annual | 90 min | Pending |
| AD-1084 | Sameer Bhat | Customer Empathy | Annual | 60 min | Completed |
| AD-1084 | Sameer Bhat | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1084 | Sameer Bhat | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1084 | Sameer Bhat | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1084 | Sameer Bhat | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1084 | Sameer Bhat | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1085 | Harsh Naidu | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1085 | Harsh Naidu | POSH Awareness | Annual | 45 min | Completed |
| AD-1085 | Harsh Naidu | Code of Conduct | Annual | 30 min | Completed |
| AD-1085 | Harsh Naidu | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1085 | Harsh Naidu | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1085 | Harsh Naidu | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1085 | Harsh Naidu | First Aid Basics | Biennial | 90 min | Pending |
| AD-1085 | Harsh Naidu | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1085 | Harsh Naidu | Secure Code Review | Annual | 90 min | Pending |
| AD-1085 | Harsh Naidu | Customer Empathy | Annual | 60 min | Completed |
| AD-1085 | Harsh Naidu | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1085 | Harsh Naidu | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1085 | Harsh Naidu | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1085 | Harsh Naidu | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1085 | Harsh Naidu | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1086 | Vishal Pillai | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1086 | Vishal Pillai | POSH Awareness | Annual | 45 min | Completed |
| AD-1086 | Vishal Pillai | Code of Conduct | Annual | 30 min | Pending |
| AD-1086 | Vishal Pillai | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1086 | Vishal Pillai | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1086 | Vishal Pillai | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1086 | Vishal Pillai | First Aid Basics | Biennial | 90 min | Pending |
| AD-1086 | Vishal Pillai | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1086 | Vishal Pillai | Secure Code Review | Annual | 90 min | Pending |
| AD-1086 | Vishal Pillai | Customer Empathy | Annual | 60 min | Completed |
| AD-1086 | Vishal Pillai | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1086 | Vishal Pillai | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1086 | Vishal Pillai | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1086 | Vishal Pillai | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1086 | Vishal Pillai | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1087 | Sameer Rao | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1087 | Sameer Rao | POSH Awareness | Annual | 45 min | Completed |
| AD-1087 | Sameer Rao | Code of Conduct | Annual | 30 min | Completed |
| AD-1087 | Sameer Rao | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1087 | Sameer Rao | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1087 | Sameer Rao | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1087 | Sameer Rao | First Aid Basics | Biennial | 90 min | Pending |
| AD-1087 | Sameer Rao | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1087 | Sameer Rao | Secure Code Review | Annual | 90 min | Pending |
| AD-1087 | Sameer Rao | Customer Empathy | Annual | 60 min | Pending |
| AD-1087 | Sameer Rao | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1087 | Sameer Rao | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1087 | Sameer Rao | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1087 | Sameer Rao | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1087 | Sameer Rao | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1088 | Nandini Kulkarni | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1088 | Nandini Kulkarni | POSH Awareness | Annual | 45 min | Pending |
| AD-1088 | Nandini Kulkarni | Code of Conduct | Annual | 30 min | Completed |
| AD-1088 | Nandini Kulkarni | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1088 | Nandini Kulkarni | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1088 | Nandini Kulkarni | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1088 | Nandini Kulkarni | First Aid Basics | Biennial | 90 min | Pending |
| AD-1088 | Nandini Kulkarni | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1088 | Nandini Kulkarni | Secure Code Review | Annual | 90 min | Pending |
| AD-1088 | Nandini Kulkarni | Customer Empathy | Annual | 60 min | Pending |
| AD-1088 | Nandini Kulkarni | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1088 | Nandini Kulkarni | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1088 | Nandini Kulkarni | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1088 | Nandini Kulkarni | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1088 | Nandini Kulkarni | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1089 | Kavita Naidu | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1089 | Kavita Naidu | POSH Awareness | Annual | 45 min | Pending |
| AD-1089 | Kavita Naidu | Code of Conduct | Annual | 30 min | Pending |
| AD-1089 | Kavita Naidu | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1089 | Kavita Naidu | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1089 | Kavita Naidu | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1089 | Kavita Naidu | First Aid Basics | Biennial | 90 min | Pending |
| AD-1089 | Kavita Naidu | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1089 | Kavita Naidu | Secure Code Review | Annual | 90 min | Pending |
| AD-1089 | Kavita Naidu | Customer Empathy | Annual | 60 min | Pending |
| AD-1089 | Kavita Naidu | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1089 | Kavita Naidu | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1089 | Kavita Naidu | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1089 | Kavita Naidu | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1089 | Kavita Naidu | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1090 | Tara Malhotra | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1090 | Tara Malhotra | POSH Awareness | Annual | 45 min | Pending |
| AD-1090 | Tara Malhotra | Code of Conduct | Annual | 30 min | Pending |
| AD-1090 | Tara Malhotra | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1090 | Tara Malhotra | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1090 | Tara Malhotra | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1090 | Tara Malhotra | First Aid Basics | Biennial | 90 min | Pending |
| AD-1090 | Tara Malhotra | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1090 | Tara Malhotra | Secure Code Review | Annual | 90 min | Pending |
| AD-1090 | Tara Malhotra | Customer Empathy | Annual | 60 min | Completed |
| AD-1090 | Tara Malhotra | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1090 | Tara Malhotra | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1090 | Tara Malhotra | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1090 | Tara Malhotra | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1090 | Tara Malhotra | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1091 | Kavita Mehta | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1091 | Kavita Mehta | POSH Awareness | Annual | 45 min | Pending |
| AD-1091 | Kavita Mehta | Code of Conduct | Annual | 30 min | Pending |
| AD-1091 | Kavita Mehta | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1091 | Kavita Mehta | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1091 | Kavita Mehta | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1091 | Kavita Mehta | First Aid Basics | Biennial | 90 min | Pending |
| AD-1091 | Kavita Mehta | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1091 | Kavita Mehta | Secure Code Review | Annual | 90 min | Pending |
| AD-1091 | Kavita Mehta | Customer Empathy | Annual | 60 min | Pending |
| AD-1091 | Kavita Mehta | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1091 | Kavita Mehta | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1091 | Kavita Mehta | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1091 | Kavita Mehta | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1091 | Kavita Mehta | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1092 | Varun Mukherjee | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1092 | Varun Mukherjee | POSH Awareness | Annual | 45 min | Pending |
| AD-1092 | Varun Mukherjee | Code of Conduct | Annual | 30 min | Pending |
| AD-1092 | Varun Mukherjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1092 | Varun Mukherjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1092 | Varun Mukherjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1092 | Varun Mukherjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1092 | Varun Mukherjee | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1092 | Varun Mukherjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1092 | Varun Mukherjee | Customer Empathy | Annual | 60 min | Completed |
| AD-1092 | Varun Mukherjee | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1092 | Varun Mukherjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1092 | Varun Mukherjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1092 | Varun Mukherjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1092 | Varun Mukherjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1093 | Swati Saxena | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1093 | Swati Saxena | POSH Awareness | Annual | 45 min | Pending |
| AD-1093 | Swati Saxena | Code of Conduct | Annual | 30 min | Pending |
| AD-1093 | Swati Saxena | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1093 | Swati Saxena | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1093 | Swati Saxena | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1093 | Swati Saxena | First Aid Basics | Biennial | 90 min | Pending |
| AD-1093 | Swati Saxena | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1093 | Swati Saxena | Secure Code Review | Annual | 90 min | Pending |
| AD-1093 | Swati Saxena | Customer Empathy | Annual | 60 min | Pending |
| AD-1093 | Swati Saxena | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1093 | Swati Saxena | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1093 | Swati Saxena | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1093 | Swati Saxena | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1093 | Swati Saxena | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1094 | Aisha Das | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1094 | Aisha Das | POSH Awareness | Annual | 45 min | Completed |
| AD-1094 | Aisha Das | Code of Conduct | Annual | 30 min | Completed |
| AD-1094 | Aisha Das | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1094 | Aisha Das | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1094 | Aisha Das | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1094 | Aisha Das | First Aid Basics | Biennial | 90 min | Pending |
| AD-1094 | Aisha Das | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1094 | Aisha Das | Secure Code Review | Annual | 90 min | Pending |
| AD-1094 | Aisha Das | Customer Empathy | Annual | 60 min | Pending |
| AD-1094 | Aisha Das | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1094 | Aisha Das | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1094 | Aisha Das | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1094 | Aisha Das | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1094 | Aisha Das | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1095 | Megha Joshi | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1095 | Megha Joshi | POSH Awareness | Annual | 45 min | Pending |
| AD-1095 | Megha Joshi | Code of Conduct | Annual | 30 min | Completed |
| AD-1095 | Megha Joshi | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1095 | Megha Joshi | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1095 | Megha Joshi | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1095 | Megha Joshi | First Aid Basics | Biennial | 90 min | Pending |
| AD-1095 | Megha Joshi | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1095 | Megha Joshi | Secure Code Review | Annual | 90 min | Pending |
| AD-1095 | Megha Joshi | Customer Empathy | Annual | 60 min | Completed |
| AD-1095 | Megha Joshi | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1095 | Megha Joshi | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1095 | Megha Joshi | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1095 | Megha Joshi | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1095 | Megha Joshi | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1096 | Sanya Rao | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1096 | Sanya Rao | POSH Awareness | Annual | 45 min | Pending |
| AD-1096 | Sanya Rao | Code of Conduct | Annual | 30 min | Pending |
| AD-1096 | Sanya Rao | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1096 | Sanya Rao | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1096 | Sanya Rao | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1096 | Sanya Rao | First Aid Basics | Biennial | 90 min | Pending |
| AD-1096 | Sanya Rao | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1096 | Sanya Rao | Secure Code Review | Annual | 90 min | Pending |
| AD-1096 | Sanya Rao | Customer Empathy | Annual | 60 min | Pending |
| AD-1096 | Sanya Rao | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1096 | Sanya Rao | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1096 | Sanya Rao | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1096 | Sanya Rao | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1096 | Sanya Rao | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1097 | Shreya Nair | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1097 | Shreya Nair | POSH Awareness | Annual | 45 min | Completed |
| AD-1097 | Shreya Nair | Code of Conduct | Annual | 30 min | Completed |
| AD-1097 | Shreya Nair | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1097 | Shreya Nair | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1097 | Shreya Nair | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1097 | Shreya Nair | First Aid Basics | Biennial | 90 min | Pending |
| AD-1097 | Shreya Nair | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1097 | Shreya Nair | Secure Code Review | Annual | 90 min | Pending |
| AD-1097 | Shreya Nair | Customer Empathy | Annual | 60 min | Pending |
| AD-1097 | Shreya Nair | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1097 | Shreya Nair | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1097 | Shreya Nair | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1097 | Shreya Nair | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1097 | Shreya Nair | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1098 | Dev Nair | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1098 | Dev Nair | POSH Awareness | Annual | 45 min | Completed |
| AD-1098 | Dev Nair | Code of Conduct | Annual | 30 min | Pending |
| AD-1098 | Dev Nair | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1098 | Dev Nair | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1098 | Dev Nair | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1098 | Dev Nair | First Aid Basics | Biennial | 90 min | Pending |
| AD-1098 | Dev Nair | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1098 | Dev Nair | Secure Code Review | Annual | 90 min | Pending |
| AD-1098 | Dev Nair | Customer Empathy | Annual | 60 min | Completed |
| AD-1098 | Dev Nair | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1098 | Dev Nair | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1098 | Dev Nair | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1098 | Dev Nair | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1098 | Dev Nair | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1099 | Vivek Singh | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1099 | Vivek Singh | POSH Awareness | Annual | 45 min | Pending |
| AD-1099 | Vivek Singh | Code of Conduct | Annual | 30 min | Completed |
| AD-1099 | Vivek Singh | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1099 | Vivek Singh | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1099 | Vivek Singh | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1099 | Vivek Singh | First Aid Basics | Biennial | 90 min | Pending |
| AD-1099 | Vivek Singh | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1099 | Vivek Singh | Secure Code Review | Annual | 90 min | Pending |
| AD-1099 | Vivek Singh | Customer Empathy | Annual | 60 min | Pending |
| AD-1099 | Vivek Singh | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1099 | Vivek Singh | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1099 | Vivek Singh | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1099 | Vivek Singh | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1099 | Vivek Singh | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1100 | Farhan Mehta | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1100 | Farhan Mehta | POSH Awareness | Annual | 45 min | Completed |
| AD-1100 | Farhan Mehta | Code of Conduct | Annual | 30 min | Pending |
| AD-1100 | Farhan Mehta | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1100 | Farhan Mehta | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1100 | Farhan Mehta | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1100 | Farhan Mehta | First Aid Basics | Biennial | 90 min | Pending |
| AD-1100 | Farhan Mehta | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1100 | Farhan Mehta | Secure Code Review | Annual | 90 min | Pending |
| AD-1100 | Farhan Mehta | Customer Empathy | Annual | 60 min | Completed |
| AD-1100 | Farhan Mehta | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1100 | Farhan Mehta | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1100 | Farhan Mehta | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1100 | Farhan Mehta | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1100 | Farhan Mehta | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1101 | Naveen Mehta | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1101 | Naveen Mehta | POSH Awareness | Annual | 45 min | Pending |
| AD-1101 | Naveen Mehta | Code of Conduct | Annual | 30 min | Pending |
| AD-1101 | Naveen Mehta | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1101 | Naveen Mehta | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1101 | Naveen Mehta | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1101 | Naveen Mehta | First Aid Basics | Biennial | 90 min | Pending |
| AD-1101 | Naveen Mehta | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1101 | Naveen Mehta | Secure Code Review | Annual | 90 min | Pending |
| AD-1101 | Naveen Mehta | Customer Empathy | Annual | 60 min | Completed |
| AD-1101 | Naveen Mehta | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1101 | Naveen Mehta | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1101 | Naveen Mehta | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1101 | Naveen Mehta | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1101 | Naveen Mehta | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1102 | Vishal Nair | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1102 | Vishal Nair | POSH Awareness | Annual | 45 min | Pending |
| AD-1102 | Vishal Nair | Code of Conduct | Annual | 30 min | Pending |
| AD-1102 | Vishal Nair | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1102 | Vishal Nair | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1102 | Vishal Nair | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1102 | Vishal Nair | First Aid Basics | Biennial | 90 min | Pending |
| AD-1102 | Vishal Nair | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1102 | Vishal Nair | Secure Code Review | Annual | 90 min | Pending |
| AD-1102 | Vishal Nair | Customer Empathy | Annual | 60 min | Pending |
| AD-1102 | Vishal Nair | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1102 | Vishal Nair | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1102 | Vishal Nair | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1102 | Vishal Nair | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1102 | Vishal Nair | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1103 | Yash Singh | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1103 | Yash Singh | POSH Awareness | Annual | 45 min | Completed |
| AD-1103 | Yash Singh | Code of Conduct | Annual | 30 min | Completed |
| AD-1103 | Yash Singh | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1103 | Yash Singh | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1103 | Yash Singh | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1103 | Yash Singh | First Aid Basics | Biennial | 90 min | Pending |
| AD-1103 | Yash Singh | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1103 | Yash Singh | Secure Code Review | Annual | 90 min | Pending |
| AD-1103 | Yash Singh | Customer Empathy | Annual | 60 min | Pending |
| AD-1103 | Yash Singh | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1103 | Yash Singh | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1103 | Yash Singh | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1103 | Yash Singh | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1103 | Yash Singh | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1104 | Tanmay Reddy | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1104 | Tanmay Reddy | POSH Awareness | Annual | 45 min | Pending |
| AD-1104 | Tanmay Reddy | Code of Conduct | Annual | 30 min | Completed |
| AD-1104 | Tanmay Reddy | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1104 | Tanmay Reddy | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1104 | Tanmay Reddy | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1104 | Tanmay Reddy | First Aid Basics | Biennial | 90 min | Pending |
| AD-1104 | Tanmay Reddy | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1104 | Tanmay Reddy | Secure Code Review | Annual | 90 min | Pending |
| AD-1104 | Tanmay Reddy | Customer Empathy | Annual | 60 min | Completed |
| AD-1104 | Tanmay Reddy | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1104 | Tanmay Reddy | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1104 | Tanmay Reddy | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1104 | Tanmay Reddy | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1104 | Tanmay Reddy | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1105 | Divya Rao | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1105 | Divya Rao | POSH Awareness | Annual | 45 min | Completed |
| AD-1105 | Divya Rao | Code of Conduct | Annual | 30 min | Completed |
| AD-1105 | Divya Rao | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1105 | Divya Rao | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1105 | Divya Rao | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1105 | Divya Rao | First Aid Basics | Biennial | 90 min | Pending |
| AD-1105 | Divya Rao | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1105 | Divya Rao | Secure Code Review | Annual | 90 min | Pending |
| AD-1105 | Divya Rao | Customer Empathy | Annual | 60 min | Completed |
| AD-1105 | Divya Rao | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1105 | Divya Rao | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1105 | Divya Rao | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1105 | Divya Rao | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1105 | Divya Rao | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1106 | Kavya Naidu | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1106 | Kavya Naidu | POSH Awareness | Annual | 45 min | Pending |
| AD-1106 | Kavya Naidu | Code of Conduct | Annual | 30 min | Completed |
| AD-1106 | Kavya Naidu | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1106 | Kavya Naidu | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1106 | Kavya Naidu | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1106 | Kavya Naidu | First Aid Basics | Biennial | 90 min | Pending |
| AD-1106 | Kavya Naidu | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1106 | Kavya Naidu | Secure Code Review | Annual | 90 min | Pending |
| AD-1106 | Kavya Naidu | Customer Empathy | Annual | 60 min | Completed |
| AD-1106 | Kavya Naidu | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1106 | Kavya Naidu | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1106 | Kavya Naidu | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1106 | Kavya Naidu | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1106 | Kavya Naidu | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1107 | Rahul Joshi | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1107 | Rahul Joshi | POSH Awareness | Annual | 45 min | Pending |
| AD-1107 | Rahul Joshi | Code of Conduct | Annual | 30 min | Pending |
| AD-1107 | Rahul Joshi | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1107 | Rahul Joshi | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1107 | Rahul Joshi | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1107 | Rahul Joshi | First Aid Basics | Biennial | 90 min | Pending |
| AD-1107 | Rahul Joshi | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1107 | Rahul Joshi | Secure Code Review | Annual | 90 min | Pending |
| AD-1107 | Rahul Joshi | Customer Empathy | Annual | 60 min | Pending |
| AD-1107 | Rahul Joshi | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1107 | Rahul Joshi | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1107 | Rahul Joshi | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1107 | Rahul Joshi | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1107 | Rahul Joshi | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1108 | Lakshmi Deshpande | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1108 | Lakshmi Deshpande | POSH Awareness | Annual | 45 min | Pending |
| AD-1108 | Lakshmi Deshpande | Code of Conduct | Annual | 30 min | Pending |
| AD-1108 | Lakshmi Deshpande | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1108 | Lakshmi Deshpande | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1108 | Lakshmi Deshpande | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1108 | Lakshmi Deshpande | First Aid Basics | Biennial | 90 min | Pending |
| AD-1108 | Lakshmi Deshpande | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1108 | Lakshmi Deshpande | Secure Code Review | Annual | 90 min | Pending |
| AD-1108 | Lakshmi Deshpande | Customer Empathy | Annual | 60 min | Completed |
| AD-1108 | Lakshmi Deshpande | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1108 | Lakshmi Deshpande | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1108 | Lakshmi Deshpande | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1108 | Lakshmi Deshpande | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1108 | Lakshmi Deshpande | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1109 | Sanya Trivedi | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1109 | Sanya Trivedi | POSH Awareness | Annual | 45 min | Pending |
| AD-1109 | Sanya Trivedi | Code of Conduct | Annual | 30 min | Pending |
| AD-1109 | Sanya Trivedi | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1109 | Sanya Trivedi | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1109 | Sanya Trivedi | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1109 | Sanya Trivedi | First Aid Basics | Biennial | 90 min | Pending |
| AD-1109 | Sanya Trivedi | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1109 | Sanya Trivedi | Secure Code Review | Annual | 90 min | Pending |
| AD-1109 | Sanya Trivedi | Customer Empathy | Annual | 60 min | Completed |
| AD-1109 | Sanya Trivedi | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1109 | Sanya Trivedi | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1109 | Sanya Trivedi | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1109 | Sanya Trivedi | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1109 | Sanya Trivedi | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1110 | Vivek Malhotra | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1110 | Vivek Malhotra | POSH Awareness | Annual | 45 min | Pending |
| AD-1110 | Vivek Malhotra | Code of Conduct | Annual | 30 min | Pending |
| AD-1110 | Vivek Malhotra | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1110 | Vivek Malhotra | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1110 | Vivek Malhotra | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1110 | Vivek Malhotra | First Aid Basics | Biennial | 90 min | Pending |
| AD-1110 | Vivek Malhotra | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1110 | Vivek Malhotra | Secure Code Review | Annual | 90 min | Pending |
| AD-1110 | Vivek Malhotra | Customer Empathy | Annual | 60 min | Pending |
| AD-1110 | Vivek Malhotra | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1110 | Vivek Malhotra | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1110 | Vivek Malhotra | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1110 | Vivek Malhotra | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1110 | Vivek Malhotra | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1111 | Vishal Bhat | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1111 | Vishal Bhat | POSH Awareness | Annual | 45 min | Completed |
| AD-1111 | Vishal Bhat | Code of Conduct | Annual | 30 min | Completed |
| AD-1111 | Vishal Bhat | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1111 | Vishal Bhat | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1111 | Vishal Bhat | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1111 | Vishal Bhat | First Aid Basics | Biennial | 90 min | Pending |
| AD-1111 | Vishal Bhat | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1111 | Vishal Bhat | Secure Code Review | Annual | 90 min | Pending |
| AD-1111 | Vishal Bhat | Customer Empathy | Annual | 60 min | Pending |
| AD-1111 | Vishal Bhat | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1111 | Vishal Bhat | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1111 | Vishal Bhat | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1111 | Vishal Bhat | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1111 | Vishal Bhat | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1112 | Lakshmi Mehta | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1112 | Lakshmi Mehta | POSH Awareness | Annual | 45 min | Pending |
| AD-1112 | Lakshmi Mehta | Code of Conduct | Annual | 30 min | Completed |
| AD-1112 | Lakshmi Mehta | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1112 | Lakshmi Mehta | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1112 | Lakshmi Mehta | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1112 | Lakshmi Mehta | First Aid Basics | Biennial | 90 min | Pending |
| AD-1112 | Lakshmi Mehta | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1112 | Lakshmi Mehta | Secure Code Review | Annual | 90 min | Pending |
| AD-1112 | Lakshmi Mehta | Customer Empathy | Annual | 60 min | Pending |
| AD-1112 | Lakshmi Mehta | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1112 | Lakshmi Mehta | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1112 | Lakshmi Mehta | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1112 | Lakshmi Mehta | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1112 | Lakshmi Mehta | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1113 | Siddharth Qureshi | Security Awareness 101 | Annual | 60 min | Completed |
| AD-1113 | Siddharth Qureshi | POSH Awareness | Annual | 45 min | Completed |
| AD-1113 | Siddharth Qureshi | Code of Conduct | Annual | 30 min | Pending |
| AD-1113 | Siddharth Qureshi | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1113 | Siddharth Qureshi | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1113 | Siddharth Qureshi | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1113 | Siddharth Qureshi | First Aid Basics | Biennial | 90 min | Pending |
| AD-1113 | Siddharth Qureshi | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1113 | Siddharth Qureshi | Secure Code Review | Annual | 90 min | Pending |
| AD-1113 | Siddharth Qureshi | Customer Empathy | Annual | 60 min | Completed |
| AD-1113 | Siddharth Qureshi | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1113 | Siddharth Qureshi | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1113 | Siddharth Qureshi | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1113 | Siddharth Qureshi | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1113 | Siddharth Qureshi | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1114 | Aditya Chatterjee | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1114 | Aditya Chatterjee | POSH Awareness | Annual | 45 min | Pending |
| AD-1114 | Aditya Chatterjee | Code of Conduct | Annual | 30 min | Completed |
| AD-1114 | Aditya Chatterjee | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1114 | Aditya Chatterjee | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1114 | Aditya Chatterjee | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1114 | Aditya Chatterjee | First Aid Basics | Biennial | 90 min | Pending |
| AD-1114 | Aditya Chatterjee | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1114 | Aditya Chatterjee | Secure Code Review | Annual | 90 min | Pending |
| AD-1114 | Aditya Chatterjee | Customer Empathy | Annual | 60 min | Pending |
| AD-1114 | Aditya Chatterjee | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1114 | Aditya Chatterjee | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1114 | Aditya Chatterjee | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1114 | Aditya Chatterjee | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1114 | Aditya Chatterjee | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1115 | Karthik Kulkarni | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1115 | Karthik Kulkarni | POSH Awareness | Annual | 45 min | Pending |
| AD-1115 | Karthik Kulkarni | Code of Conduct | Annual | 30 min | Pending |
| AD-1115 | Karthik Kulkarni | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1115 | Karthik Kulkarni | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1115 | Karthik Kulkarni | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1115 | Karthik Kulkarni | First Aid Basics | Biennial | 90 min | Pending |
| AD-1115 | Karthik Kulkarni | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1115 | Karthik Kulkarni | Secure Code Review | Annual | 90 min | Pending |
| AD-1115 | Karthik Kulkarni | Customer Empathy | Annual | 60 min | Pending |
| AD-1115 | Karthik Kulkarni | Manager Effectiveness | Annual | 180 min | Pending |
| AD-1115 | Karthik Kulkarni | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1115 | Karthik Kulkarni | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1115 | Karthik Kulkarni | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1115 | Karthik Kulkarni | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1116 | Manish Nair | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1116 | Manish Nair | POSH Awareness | Annual | 45 min | Pending |
| AD-1116 | Manish Nair | Code of Conduct | Annual | 30 min | Pending |
| AD-1116 | Manish Nair | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1116 | Manish Nair | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1116 | Manish Nair | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1116 | Manish Nair | First Aid Basics | Biennial | 90 min | Pending |
| AD-1116 | Manish Nair | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1116 | Manish Nair | Secure Code Review | Annual | 90 min | Pending |
| AD-1116 | Manish Nair | Customer Empathy | Annual | 60 min | Completed |
| AD-1116 | Manish Nair | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1116 | Manish Nair | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1116 | Manish Nair | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1116 | Manish Nair | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1116 | Manish Nair | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1117 | Pallavi Singh | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1117 | Pallavi Singh | POSH Awareness | Annual | 45 min | Completed |
| AD-1117 | Pallavi Singh | Code of Conduct | Annual | 30 min | Completed |
| AD-1117 | Pallavi Singh | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1117 | Pallavi Singh | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1117 | Pallavi Singh | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1117 | Pallavi Singh | First Aid Basics | Biennial | 90 min | Pending |
| AD-1117 | Pallavi Singh | Cloud Security Essentials | Annual | 120 min | Completed |
| AD-1117 | Pallavi Singh | Secure Code Review | Annual | 90 min | Pending |
| AD-1117 | Pallavi Singh | Customer Empathy | Annual | 60 min | Pending |
| AD-1117 | Pallavi Singh | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1117 | Pallavi Singh | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1117 | Pallavi Singh | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1117 | Pallavi Singh | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1117 | Pallavi Singh | Data Handling & Classification | Annual | 40 min | Pending |
| AD-1118 | Kabir Naidu | Security Awareness 101 | Annual | 60 min | Pending |
| AD-1118 | Kabir Naidu | POSH Awareness | Annual | 45 min | Pending |
| AD-1118 | Kabir Naidu | Code of Conduct | Annual | 30 min | Pending |
| AD-1118 | Kabir Naidu | Data Privacy (DPDP Act) | Annual | 50 min | Pending |
| AD-1118 | Kabir Naidu | Anti-Phishing Drill | Quarterly | 20 min | Pending |
| AD-1118 | Kabir Naidu | Fire Safety & Evacuation | Annual | 40 min | Pending |
| AD-1118 | Kabir Naidu | First Aid Basics | Biennial | 90 min | Pending |
| AD-1118 | Kabir Naidu | Cloud Security Essentials | Annual | 120 min | Pending |
| AD-1118 | Kabir Naidu | Secure Code Review | Annual | 90 min | Pending |
| AD-1118 | Kabir Naidu | Customer Empathy | Annual | 60 min | Completed |
| AD-1118 | Kabir Naidu | Manager Effectiveness | Annual | 180 min | Completed |
| AD-1118 | Kabir Naidu | Anti-Bribery & Corruption | Annual | 40 min | Pending |
| AD-1118 | Kabir Naidu | Insider Threat Awareness | Annual | 45 min | Pending |
| AD-1118 | Kabir Naidu | Incident Response Tabletop | Half-yearly | 150 min | Pending |
| AD-1118 | Kabir Naidu | Data Handling & Classification | Annual | 40 min | Pending |

## 8. Forms

### Incident Report

| Field | Entry |
|---|---|
| Date | ________________ |
| Category | ________________ |
| Systems affected | ________________ |
| Severity | ________________ |
| Description | ________________ |

### Access Request

| Field | Entry |
|---|---|
| Employee ID | ________________ |
| System | ________________ |
| Role | ________________ |
| Justification | ________________ |
| Approver | ________________ |

### Exception Request

| Field | Entry |
|---|---|
| Policy clause | ________________ |
| Reason | ________________ |
| Duration | ________________ |
| Risk accepted by | ________________ |

## 9. Frequently Asked Questions

**Q:** Is MFA mandatory?  
**A:** Yes, for every company account.

**Q:** What is the minimum password length?  
**A:** Fourteen characters.

**Q:** How fast must I report an incident?  
**A:** Within one hour of discovery.

**Q:** Can I use a USB drive?  
**A:** USB mass storage is blocked by default and needs approval.

**Q:** Who owns the security policy?  
**A:** The Head of Information Security.

**Q:** Is salary data confidential?  
**A:** Yes; it is classified Confidential with need-to-know access.

**Q:** Are security logs retained?  
**A:** Yes, for 90 days.

**Q:** Is MFA mandatory?  
**A:** Yes, for every company account.

**Q:** What is the minimum password length?  
**A:** Fourteen characters.

**Q:** How fast must I report an incident?  
**A:** Within one hour of discovery.

**Q:** Can I use a USB drive?  
**A:** USB mass storage is blocked by default and needs approval.

**Q:** Who owns the security policy?  
**A:** The Head of Information Security.

**Q:** Is salary data confidential?  
**A:** Yes; it is classified Confidential with need-to-know access.

**Q:** Are security logs retained?  
**A:** Yes, for 90 days.

**Q:** Is MFA mandatory?  
**A:** Yes, for every company account.

**Q:** What is the minimum password length?  
**A:** Fourteen characters.

**Q:** How fast must I report an incident?  
**A:** Within one hour of discovery.

**Q:** Can I use a USB drive?  
**A:** USB mass storage is blocked by default and needs approval.

**Q:** Who owns the security policy?  
**A:** The Head of Information Security.

**Q:** Is salary data confidential?  
**A:** Yes; it is classified Confidential with need-to-know access.

**Q:** Are security logs retained?  
**A:** Yes, for 90 days.

**Q:** Is MFA mandatory?  
**A:** Yes, for every company account.

**Q:** What is the minimum password length?  
**A:** Fourteen characters.

**Q:** How fast must I report an incident?  
**A:** Within one hour of discovery.

**Q:** Can I use a USB drive?  
**A:** USB mass storage is blocked by default and needs approval.

**Q:** Who owns the security policy?  
**A:** The Head of Information Security.

**Q:** Is salary data confidential?  
**A:** Yes; it is classified Confidential with need-to-know access.

**Q:** Are security logs retained?  
**A:** Yes, for 90 days.

*This document is synthetic and generated for an Agentic RAG demo.*
