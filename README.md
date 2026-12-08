## Company profile: North London Reds Ltd

North London Reds Ltd is a UK-based sports fintech with around 1,000 staff and £150m annual revenue. Its app lets US sports fans buy tickets, pay in-stadium and hold a digital wallet. The platform runs on AWS.

### Business Objectives
1. Growth: Reach 5 million active US wallet users by 2028.
2. Availability: Keep payments available 99.95% of the time on match days.
3. Compliance: Pass the annual PCI DSS assessment with no major findings.
4. Data protection: Have zero reportable personal data breaches.
5. Partnerships: Keep every stadium partner on a renewed contract, with no breaches of contractual SLAs.

### Critical Assets
1. Customer Wallet Database: Balances and Card Tokens for Users
2. Card Payment Service: Money Transfer Service (for account to account transfers / purchases of tickets from customers)
3. Point of Sale Integration: Hardware / Software which facilitates sale at site of sales (stadiums)
4. Personal Identifiable Information of Customers (PII): personal data of customers 
5. Login Service: Access to application for customers login details for app

### Regulatory Landscape
1. PCI DSS
2. US State Privacy Laws 
3. UK GDPR
4. US state money transmitter licences

### Environment
- AWS, multi-account, managed with Terraform
- Root credentials are centrally managed (no standing root password);
  day-to-day access uses an MFA-protected identity.

  
 ## Risk Appetite 
North London Reds accepts moderate risk to grow its US user base strongly, but has low appetite for anything that threatens payment availability or the confidentiality of customer data.

| Category | Appetite | Tolerance | Protects |
|---|---|---|---|
| Availability | Low | No more than 20 minutes of unplanned payment downtime per month | Objective 2 |
| Data protection | Low | Zero reportable breaches; any confirmed exposure of customer data escalated to the board within 24 hours | Objective 4 |
| Compliance | Low | No PCI DSS finding left open for more than 30 days | Objective 3 |
| Third party | Low | No critical supplier below its contractual SLA for more than one month in a quarter | Objective 5 |
| Growth / innovation | Moderate | New features may launch with known low-rated risks, if each has an owner and a fix date within 90 days | Objective 1 |