# WaiverPro Documentation Compliance Report

> This is an automated compliance check, not a replacement for manual QA or product-owner review.

Generated at: `2026-06-18T20:26:00.894230+00:00`

## Summary

- Guideline source: `C:\Users\PATTAN AZFAR\Downloads\WaiverPro-User-Guidelines.pdf`
- Parsed pages: 27
- Parsed rules: 140
- Captured routes: 16 / 16
- Extracted UI components: 2369
- Discrepancies: 10
- Manual review items: 0
- Automated passes: 130
- Comparison trace: `F:\CAP\outputs\data\comparison_results.jsonl`

## Method

This agent uses structured guideline rules derived from the WaiverPro manual as a retrieval layer. Each check is tied to a guideline section citation, a UI element type, captured selector evidence, screenshot evidence when available, and a rule-specific discrepancy explanation. Text labels and placeholders are used to identify UI elements; the primary target is UI structure and behavior, not global page text matching.

## Discrepancies

### 1. Section 3: Signing In - Password recovery

- Page URL: interaction:forgot-password
- Component type: navigation_item
- Component selector: text=Forgot your password?
- Actual text content: Forgot password click did not start a visible recovery flow (changed_url=False, changed_text=False, has_recovery_ui=True, before_url=https://white-cliff-0bca3ed00.1.azurestaticapps.net/login, after_url=https://white-cliff-0bca3ed00.1.azurestaticapps.net/login)
- Expected text content: Forgot your password? begins password recovery
- Guideline reference: Section 3: Signing In - Password recovery
- Discrepancy flag: true
- Discrepancy reason: The guideline says the Forgot your password? link should begin recovery, but after clicking it the captured UI did not show a URL change or visible recovery UI. This is a functional UI discrepancy, not a text-label mismatch.
- Screenshot path: F:\CAP\outputs\screenshots\interaction__forgot-password.png
- Retrieved at: 2026-06-18T20:25:18.549326+00:00

### 2. Section 9: User Management

- Page URL: /dashboard/user-management
- Component type: text_block
- Component selector: #root \| [data-testid="app-root"] \| [data-testid="app-layout"] \| body > div > div > div > div \| div > div > div > aside > div
- Actual text content: #root: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour User Management 12 AD Member (4) Pending Invites 18 Invite User Name Email Associated Facilities Last Updated Actions Siva Siva siddakasivareddy@gmail.com 3 2 months ago adam smiths adam.smith@gmail.com 3 4 months ago Siva reddy sivareddy103@gmail.com 3 4 months ago Partner Admin admin@firstupconsultants.com 6 4 months ago Rows per page 10 Page 1 of 1 \| [data-testid="app-root"]: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour User Management 12 AD Member (4) Pending Invites 18 Invite User Name Email Associated Facilities Last Updated Actions Siva Siva siddakasivareddy@gmail.com 3 2 months ago adam smiths adam.smith@gmail.com 3 4 months ago Siva reddy sivareddy103@gmail.com 3 4 months ago Partner Admin admin@firstupconsultants.com 6 4 months ago Rows per page 10 Page 1 of 1 \| [data-testid="app-layout"]: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour User Management 12 AD Member (4) Pending Invites 18 Invite User Name Email Associated Facilities Last Updated Actions Siva Siva siddakasivareddy@gmail.com 3 2 months ago adam smiths adam.smith@gmail.com 3 4 months ago Siva reddy sivareddy103@gmail.com 3 4 months ago Partner Admin admin@firstupconsultants.com 6 4 months ago Rows per page 10 Page 1 of 1 \| body > div > div > div > div: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Manageme
- Expected text content: Members
- Guideline reference: Section 9: User Management
- Discrepancy flag: true
- Discrepancy reason: The guideline expects `Members` for a `text_block` on `/dashboard/user-management`, but that exact text was not found after capturing the rendered page. The report lists 49 captured candidate component(s) using same component_type so the mismatch can be reproduced from the screenshot and selectors.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__user-management.png
- Retrieved at: 2026-06-18T20:25:44.592624+00:00

### 3. Section 10: Announcements

- Page URL: /dashboard/announcements
- Component type: text_block
- Component selector: #root \| [data-testid="app-root"] \| [data-testid="app-layout"] \| body > div > div > div > div \| div > div > div > aside > div
- Actual text content: #root: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026 \| [data-testid="app-root"]: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026 \| [data-testid="app-layout"]: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026 \| body > div > div > div > div: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management
- Expected text content: Active
- Guideline reference: Section 10: Announcements
- Discrepancy flag: true
- Discrepancy reason: The guideline expects `Active` for a `text_block` on `/dashboard/announcements`, but that exact text was not found after capturing the rendered page. The report lists 60 captured candidate component(s) using same component_type so the mismatch can be reproduced from the screenshot and selectors.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__announcements.png
- Retrieved at: 2026-06-18T20:25:46.127705+00:00

### 4. Section 10: Announcements

- Page URL: /dashboard/announcements
- Component type: text_block
- Component selector: #root \| [data-testid="app-root"] \| [data-testid="app-layout"] \| body > div > div > div > div \| div > div > div > aside > div
- Actual text content: #root: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026 \| [data-testid="app-root"]: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026 \| [data-testid="app-layout"]: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026 \| body > div > div > div > div: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management
- Expected text content: Upcoming
- Guideline reference: Section 10: Announcements
- Discrepancy flag: true
- Discrepancy reason: The guideline expects `Upcoming` for a `text_block` on `/dashboard/announcements`, but that exact text was not found after capturing the rendered page. The report lists 60 captured candidate component(s) using same component_type so the mismatch can be reproduced from the screenshot and selectors.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__announcements.png
- Retrieved at: 2026-06-18T20:25:46.127705+00:00

### 5. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: text_block
- Component selector: #root \| [data-testid="app-root"] \| [data-testid="app-layout"] \| body > div > div > div > div \| div > div > div > aside > div
- Actual text content: #root: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 re
- Expected text content: In Progress
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: true
- Discrepancy reason: The guideline expects `In Progress` for a `text_block` on `/dashboard/tickets`, but that exact text was not found after capturing the rendered page. The report lists 359 captured candidate component(s) using same component_type so the mismatch can be reproduced from the screenshot and selectors.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.339296+00:00

### 6. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: text_block
- Component selector: #root \| [data-testid="app-root"] \| [data-testid="app-layout"] \| body > div > div > div > div \| div > div > div > aside > div
- Actual text content: #root: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 re
- Expected text content: Resolved
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: true
- Discrepancy reason: The guideline expects `Resolved` for a `text_block` on `/dashboard/tickets`, but that exact text was not found after capturing the rendered page. The report lists 359 captured candidate component(s) using same component_type so the mismatch can be reproduced from the screenshot and selectors.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.339296+00:00

### 7. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: text_block
- Component selector: #root \| [data-testid="app-root"] \| [data-testid="app-layout"] \| body > div > div > div > div \| div > div > div > aside > div
- Actual text content: #root: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 re
- Expected text content: Closed
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: true
- Discrepancy reason: The guideline expects `Closed` for a `text_block` on `/dashboard/tickets`, but that exact text was not found after capturing the rendered page. The report lists 359 captured candidate component(s) using same component_type so the mismatch can be reproduced from the screenshot and selectors.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.339296+00:00

### 8. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: text_block
- Component selector: #root \| [data-testid="app-root"] \| [data-testid="app-layout"] \| body > div > div > div > div \| div > div > div > aside > div
- Actual text content: #root: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 re
- Expected text content: High
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: true
- Discrepancy reason: The guideline expects `High` for a `text_block` on `/dashboard/tickets`, but that exact text was not found after capturing the rendered page. The report lists 359 captured candidate component(s) using same component_type so the mismatch can be reproduced from the screenshot and selectors.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.339296+00:00

### 9. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: text_block
- Component selector: #root \| [data-testid="app-root"] \| [data-testid="app-layout"] \| body > div > div > div > div \| div > div > div > aside > div
- Actual text content: #root: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 re
- Expected text content: Low
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: true
- Discrepancy reason: The guideline expects `Low` for a `text_block` on `/dashboard/tickets`, but that exact text was not found after capturing the rendered page. The report lists 359 captured candidate component(s) using same component_type so the mismatch can be reproduced from the screenshot and selectors.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.339296+00:00

### 10. Section 11: Support - Contact details

- Page URL: /dashboard/contact
- Component type: text_block
- Component selector: #root \| [data-testid="app-root"] \| [data-testid="app-layout"] \| body > div > div > div > div \| div > div > div > aside > div
- Actual text content: #root: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Contact Get in touch with our support team 12 AD Send us a message Name Email Subject Message Send Message Contact Information Email support@waiverpro.com Phone +1 (555) 123-4567 Address 123 Healthcare Plaza Suite 400 New York, NY 10001 Business Hours Monday - Friday: 9:00 AM - 6:00 PM EST Saturday - Sunday: Closed Quick Response We typically respond to all inquiries within 24 hours during business days. For urgent matters, please call our support line. \| [data-testid="app-root"]: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Contact Get in touch with our support team 12 AD Send us a message Name Email Subject Message Send Message Contact Information Email support@waiverpro.com Phone +1 (555) 123-4567 Address 123 Healthcare Plaza Suite 400 New York, NY 10001 Business Hours Monday - Friday: 9:00 AM - 6:00 PM EST Saturday - Sunday: Closed Quick Response We typically respond to all inquiries within 24 hours during business days. For urgent matters, please call our support line. \| [data-testid="app-layout"]: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Contact Get in touch with our support team 12 AD Send us a message Name Email Subject Message Send Message Contact Information Email support@waiverpro.com Phone +1 (555) 123-4567 Address 123 Healthcare Plaza Suite 400 New York, NY 10001 Business Hours Monday - Friday: 9:00 AM - 6:00 PM E
- Expected text content: 123 Healthcare Plaza, Suite 400, New York, NY 10001
- Guideline reference: Section 11: Support - Contact details
- Discrepancy flag: true
- Discrepancy reason: The guideline expects `123 Healthcare Plaza, Suite 400, New York, NY 10001` for a `text_block` on `/dashboard/contact`, but that exact text was not found after capturing the rendered page. The report lists 64 captured candidate component(s) using same component_type so the mismatch can be reproduced from the screenshot and selectors.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__contact.png
- Retrieved at: 2026-06-18T20:25:53.898410+00:00


## Manual Review Queue

No checks are blocked by missing captures or ambiguous route mapping.

## Automated Passes

### 1. Section 2: Accessing WaiverPro - Landing Page

- Page URL: /
- Component type: heading
- Component selector: div > div > section:nth-of-type(1) > div > h1
- Actual text content: Healthcare Waiver Management
- Expected text content: Healthcare Waiver Management
- Guideline reference: Section 2: Accessing WaiverPro - Landing Page
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\landing.png
- Retrieved at: 2026-06-18T20:25:14.618211+00:00

### 2. Section 2: Accessing WaiverPro - Landing Page

- Page URL: /
- Component type: text_block
- Component selector: #root
- Actual text content: Getting Started Healthcare Waiver Management Streamline your regulatory waiver process from submission to approval All Waiver Programs Patient Needs Waiver (PNW) Request Program Flexibility (PF) Request Workforce Shortage Waiver (WSW) Request Patient Needs Waiver (PNW) Request Apply when the facility is seeking a waiver of the 2.4 CNA requirement to meet individual patient needs but will provide a minimum of 3.5 direct care service hours. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. 15–20 business days Processing Time 6–12 months Waiver Period Applies to individualized patient care plan modifications based on clinical needs Documented patient or family request for accommodation required Clinical assessment supporting the modification must be on file Interdisciplinary team agreement and approval is required Program Flexibility (PF) Request Apply when the facility is seeking program flexibility to regulations. The request must include justification for the program flexibility, adequate description of the alternative concept, and documentation supporting that patient care will not be compromised. The facility may request program flexibility that is intended to be emergency or routine. An approved program flexibility request is for a limited term with a start and an end date. Facilities may submit more than one application as needed. Within 60 days Processing Time 6–12 months Waiver Period Submit a detailed justification demonstrating how the alternative maintains compliance and protects residents All requests must be submitted online through WaiverPRO CDPH will respond within 60 days after all required documentation is received Approved flexibilities include an expiration date and specific terms; may be revoked if conditions are not met Workforce Shortage Waiver (WSW) Request Expired This waiver was available from Dec 29, 2025 to Apr 30, 2026 Apply when the facility is seeking a waiver of the 3.5 direct care service hours requirement and/or the 2.4 CNA hours requirement due to a workforce shortage of available and appropriate health care professionals and direct care givers. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. 15–20 business days Processing Time 6–12 months Waiver Period Facilities may not staff below 3.2 direct care hours per patient day, even with an approved waiver Only licensed freestanding SNFs (excluding GACH distinct parts, state-owned hospitals, and developmental centers) may apply Application Window: January 1 – April 1 annually; applications will not be accepted outside this timeframe One Workforce Shortage Waiver and/or one Patient Needs Waiver per year; only one may be approved Copyright © 2025 WaiverPro Privacy Policy Terms of Service
- Expected text content: Streamline your regulatory waiver process from submission to approval
- Guideline reference: Section 2: Accessing WaiverPro - Landing Page
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\landing.png
- Retrieved at: 2026-06-18T20:25:14.618174+00:00

### 3. Section 2: Accessing WaiverPro - Search waivers

- Page URL: /
- Component type: input
- Component selector: [data-testid="hero-search"]
- Actual text content: Search waivers
- Expected text content: Search waivers
- Guideline reference: Section 2: Accessing WaiverPro - Search waivers
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\landing.png
- Retrieved at: 2026-06-18T20:25:14.618215+00:00

### 4. Section 2: Accessing WaiverPro - All Waiver Programs

- Page URL: /
- Component type: text_block
- Component selector: #root
- Actual text content: Getting Started Healthcare Waiver Management Streamline your regulatory waiver process from submission to approval All Waiver Programs Patient Needs Waiver (PNW) Request Program Flexibility (PF) Request Workforce Shortage Waiver (WSW) Request Patient Needs Waiver (PNW) Request Apply when the facility is seeking a waiver of the 2.4 CNA requirement to meet individual patient needs but will provide a minimum of 3.5 direct care service hours. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. 15–20 business days Processing Time 6–12 months Waiver Period Applies to individualized patient care plan modifications based on clinical needs Documented patient or family request for accommodation required Clinical assessment supporting the modification must be on file Interdisciplinary team agreement and approval is required Program Flexibility (PF) Request Apply when the facility is seeking program flexibility to regulations. The request must include justification for the program flexibility, adequate description of the alternative concept, and documentation supporting that patient care will not be compromised. The facility may request program flexibility that is intended to be emergency or routine. An approved program flexibility request is for a limited term with a start and an end date. Facilities may submit more than one application as needed. Within 60 days Processing Time 6–12 months Waiver Period Submit a detailed justification demonstrating how the alternative maintains compliance and protects residents All requests must be submitted online through WaiverPRO CDPH will respond within 60 days after all required documentation is received Approved flexibilities include an expiration date and specific terms; may be revoked if conditions are not met Workforce Shortage Waiver (WSW) Request Expired This waiver was available from Dec 29, 2025 to Apr 30, 2026 Apply when the facility is seeking a waiver of the 3.5 direct care service hours requirement and/or the 2.4 CNA hours requirement due to a workforce shortage of available and appropriate health care professionals and direct care givers. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. 15–20 business days Processing Time 6–12 months Waiver Period Facilities may not staff below 3.2 direct care hours per patient day, even with an approved waiver Only licensed freestanding SNFs (excluding GACH distinct parts, state-owned hospitals, and developmental centers) may apply Application Window: January 1 – April 1 annually; applications will not be accepted outside this timeframe One Workforce Shortage Waiver and/or one Patient Needs Waiver per year; only one may be approved Copyright © 2025 WaiverPro Privacy Policy Terms of Service
- Expected text content: All Waiver Programs
- Guideline reference: Section 2: Accessing WaiverPro - All Waiver Programs
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\landing.png
- Retrieved at: 2026-06-18T20:25:14.618174+00:00

### 5. Section 2: Accessing WaiverPro - Getting Started

- Page URL: /
- Component type: button
- Component selector: page-text-fallback
- Actual text content: Getting Started
- Expected text content: Getting Started
- Guideline reference: Section 2: Accessing WaiverPro - Getting Started
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\landing.png
- Retrieved at: 2026-06-18T20:25:55.811076+00:00

### 6. Section 2: Accessing WaiverPro - Footer

- Page URL: /
- Component type: text_block
- Component selector: #root
- Actual text content: Getting Started Healthcare Waiver Management Streamline your regulatory waiver process from submission to approval All Waiver Programs Patient Needs Waiver (PNW) Request Program Flexibility (PF) Request Workforce Shortage Waiver (WSW) Request Patient Needs Waiver (PNW) Request Apply when the facility is seeking a waiver of the 2.4 CNA requirement to meet individual patient needs but will provide a minimum of 3.5 direct care service hours. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. 15–20 business days Processing Time 6–12 months Waiver Period Applies to individualized patient care plan modifications based on clinical needs Documented patient or family request for accommodation required Clinical assessment supporting the modification must be on file Interdisciplinary team agreement and approval is required Program Flexibility (PF) Request Apply when the facility is seeking program flexibility to regulations. The request must include justification for the program flexibility, adequate description of the alternative concept, and documentation supporting that patient care will not be compromised. The facility may request program flexibility that is intended to be emergency or routine. An approved program flexibility request is for a limited term with a start and an end date. Facilities may submit more than one application as needed. Within 60 days Processing Time 6–12 months Waiver Period Submit a detailed justification demonstrating how the alternative maintains compliance and protects residents All requests must be submitted online through WaiverPRO CDPH will respond within 60 days after all required documentation is received Approved flexibilities include an expiration date and specific terms; may be revoked if conditions are not met Workforce Shortage Waiver (WSW) Request Expired This waiver was available from Dec 29, 2025 to Apr 30, 2026 Apply when the facility is seeking a waiver of the 3.5 direct care service hours requirement and/or the 2.4 CNA hours requirement due to a workforce shortage of available and appropriate health care professionals and direct care givers. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. 15–20 business days Processing Time 6–12 months Waiver Period Facilities may not staff below 3.2 direct care hours per patient day, even with an approved waiver Only licensed freestanding SNFs (excluding GACH distinct parts, state-owned hospitals, and developmental centers) may apply Application Window: January 1 – April 1 annually; applications will not be accepted outside this timeframe One Workforce Shortage Waiver and/or one Patient Needs Waiver per year; only one may be approved Copyright © 2025 WaiverPro Privacy Policy Terms of Service
- Expected text content: Copyright © 2025 WaiverPro
- Guideline reference: Section 2: Accessing WaiverPro - Footer
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\landing.png
- Retrieved at: 2026-06-18T20:25:14.618174+00:00

### 7. Section 3: Signing In - Email field

- Page URL: /login
- Component type: input
- Component selector: #email
- Actual text content: m@example.com email
- Expected text content: m@example.com
- Guideline reference: Section 3: Signing In - Email field
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\login.png
- Retrieved at: 2026-06-18T20:25:16.146427+00:00

### 8. Section 3: Signing In - Password field

- Page URL: /login
- Component type: input
- Component selector: #password
- Actual text content: password
- Expected text content: Password
- Guideline reference: Section 3: Signing In - Password field
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\login.png
- Retrieved at: 2026-06-18T20:25:16.146487+00:00

### 9. Section 3: Signing In - Login button

- Page URL: /login
- Component type: button
- Component selector: [data-testid="btn-login"]
- Actual text content: Login
- Expected text content: Login
- Guideline reference: Section 3: Signing In - Login button
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\login.png
- Retrieved at: 2026-06-18T20:25:16.146499+00:00

### 10. Section 3: Signing In - Password recovery

- Page URL: /login
- Component type: navigation_item
- Component selector: #root
- Actual text content: WaiverPro Login to your account Enter your email below to login to your account. Email Password Forgot your password? Login
- Expected text content: Forgot your password?
- Guideline reference: Section 3: Signing In - Password recovery
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\login.png
- Retrieved at: 2026-06-18T20:25:16.146219+00:00

### 11. Section 4: Application Workspace - Sidebar

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: page-text-fallback
- Actual text content: WaiverPro
- Expected text content: WaiverPro
- Guideline reference: Section 4: Application Workspace - Sidebar
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:55.815185+00:00

### 12. Section 4: Application Workspace - Sidebar

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: page-text-fallback
- Actual text content: Healthcare Waiver Management
- Expected text content: Healthcare Waiver Management
- Guideline reference: Section 4: Application Workspace - Sidebar
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:55.818320+00:00

### 13. Section 4: Application Workspace - Primary action

- Page URL: /dashboard/my-applications
- Component type: button
- Component selector: #tour-new-application
- Actual text content: + New Application
- Expected text content: + New Application
- Guideline reference: Section 4: Application Workspace - Primary action
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854429+00:00

### 14. Section 4: Application Workspace - Navigation

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: #tour-applications
- Actual text content: My Applications
- Expected text content: My Applications
- Guideline reference: Section 4: Application Workspace - Navigation
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854443+00:00

### 15. Section 4: Application Workspace - Navigation

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: #tour-facilities
- Actual text content: Facilities
- Expected text content: Facilities
- Guideline reference: Section 4: Application Workspace - Navigation
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854469+00:00

### 16. Section 4: Application Workspace - Navigation

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: #tour-action-items
- Actual text content: Action Items
- Expected text content: Action Items
- Guideline reference: Section 4: Application Workspace - Navigation
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854495+00:00

### 17. Section 4: Application Workspace - Navigation

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: [data-testid="nav-user-management"]
- Actual text content: User Management
- Expected text content: User Management
- Guideline reference: Section 4: Application Workspace - Navigation
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854523+00:00

### 18. Section 4: Application Workspace - Navigation

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: #tour-announcements
- Actual text content: Announcements
- Expected text content: Announcements
- Guideline reference: Section 4: Application Workspace - Navigation
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854547+00:00

### 19. Section 4: Application Workspace - Navigation

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: #tour-settings
- Actual text content: Settings
- Expected text content: Settings
- Guideline reference: Section 4: Application Workspace - Navigation
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854574+00:00

### 20. Section 4: Application Workspace - Navigation

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: [data-testid="nav-faqs"]
- Actual text content: FAQs
- Expected text content: FAQs
- Guideline reference: Section 4: Application Workspace - Navigation
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854643+00:00

### 21. Section 4: Application Workspace - Navigation

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: [data-testid="nav-tickets"]
- Actual text content: Tickets
- Expected text content: Tickets
- Guideline reference: Section 4: Application Workspace - Navigation
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854673+00:00

### 22. Section 4: Application Workspace - Navigation

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: [data-testid="nav-contact"]
- Actual text content: Contact
- Expected text content: Contact
- Guideline reference: Section 4: Application Workspace - Navigation
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854699+00:00

### 23. Section 4: Application Workspace - Navigation

- Page URL: /dashboard/my-applications
- Component type: navigation_item
- Component selector: page-text-fallback
- Actual text content: Take a Tour
- Expected text content: Take a Tour
- Guideline reference: Section 4: Application Workspace - Navigation
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:55.821624+00:00

### 24. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: heading
- Component selector: div > div:nth-of-type(1) > div > div:nth-of-type(1) > h1
- Actual text content: My Applications
- Expected text content: My Applications
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854825+00:00

### 25. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: All
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 26. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Patient Needs Waiver (PNW) Request
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 27. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Program Flexibility (PF) Request
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 28. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Workforce Shortage Waiver (WSW) Request
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 29. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: All Applications
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 30. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Draft
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 31. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Submitted
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 32. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Reopen
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 33. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: In Review
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 34. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Rejected
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 35. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Approved
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 36. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Evaluator Review
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 37. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Manager Review
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 38. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Revoked
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 39. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Expired
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 40. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Waiver ID
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 41. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Name
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 42. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Facility
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 43. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Type
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 44. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Status
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 45. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Created on
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 46. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Applications by Type
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 47. Section 5: My Applications

- Page URL: /dashboard/my-applications
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Applications Overview
- Guideline reference: Section 5: My Applications
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Retrieved at: 2026-06-18T20:25:35.854214+00:00

### 48. Section 6: Submitting a New Waiver Application - Step 1

- Page URL: modal:new-application
- Component type: heading
- Component selector: [data-testid="step-waiver-type-title"]
- Actual text content: Select Waiver Type
- Expected text content: Select Waiver Type
- Guideline reference: Section 6: Submitting a New Waiver Application - Step 1
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-application.png
- Retrieved at: 2026-06-18T20:25:37.391254+00:00

### 49. Section 6: Submitting a New Waiver Application

- Page URL: modal:new-application
- Component type: text_block
- Component selector: #radix-_r_0_
- Actual text content: New Waiver Application Complete the form to submit your waiver request Waiver Type Select Location Fill Application Select Waiver Type Choose the type of waiver request that best matches your needs Patient Needs Waiver (PNW) Request Apply when the facility is seeking a waiver of the 2.4 CNA requirement to meet individual patient needs but will provide a minimum of 3.5 direct care service hours. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. Program Flexibility (PF) Request Apply when the facility is seeking program flexibility to regulations. The request must include justification for the program flexibility, adequate description of the alternative concept, and documentation supporting that patient care will not be compromised. The facility may request program flexibility that is intended to be emergency or routine. An approved program flexibility request is for a limited term with a start and an end date. Facilities may submit more than one application as needed. Workforce Shortage Waiver (WSW) Request Expired Apply when the facility is seeking a waiver of the 3.5 direct care service hours requirement and/or the 2.4 CNA hours requirement due to a workforce shortage of available and appropriate health care professionals and direct care givers. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. This waiver is no longer available This waiver was available from Dec 29, 2025 to Apr 30, 2026 Next Close
- Expected text content: Waiver Type
- Guideline reference: Section 6: Submitting a New Waiver Application
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-application.png
- Retrieved at: 2026-06-18T20:25:37.391067+00:00

### 50. Section 6: Submitting a New Waiver Application

- Page URL: modal:new-application
- Component type: text_block
- Component selector: #radix-_r_0_
- Actual text content: New Waiver Application Complete the form to submit your waiver request Waiver Type Select Location Fill Application Select Waiver Type Choose the type of waiver request that best matches your needs Patient Needs Waiver (PNW) Request Apply when the facility is seeking a waiver of the 2.4 CNA requirement to meet individual patient needs but will provide a minimum of 3.5 direct care service hours. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. Program Flexibility (PF) Request Apply when the facility is seeking program flexibility to regulations. The request must include justification for the program flexibility, adequate description of the alternative concept, and documentation supporting that patient care will not be compromised. The facility may request program flexibility that is intended to be emergency or routine. An approved program flexibility request is for a limited term with a start and an end date. Facilities may submit more than one application as needed. Workforce Shortage Waiver (WSW) Request Expired Apply when the facility is seeking a waiver of the 3.5 direct care service hours requirement and/or the 2.4 CNA hours requirement due to a workforce shortage of available and appropriate health care professionals and direct care givers. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. This waiver is no longer available This waiver was available from Dec 29, 2025 to Apr 30, 2026 Next Close
- Expected text content: Select Location
- Guideline reference: Section 6: Submitting a New Waiver Application
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-application.png
- Retrieved at: 2026-06-18T20:25:37.391067+00:00

### 51. Section 6: Submitting a New Waiver Application

- Page URL: modal:new-application
- Component type: text_block
- Component selector: #radix-_r_0_
- Actual text content: New Waiver Application Complete the form to submit your waiver request Waiver Type Select Location Fill Application Select Waiver Type Choose the type of waiver request that best matches your needs Patient Needs Waiver (PNW) Request Apply when the facility is seeking a waiver of the 2.4 CNA requirement to meet individual patient needs but will provide a minimum of 3.5 direct care service hours. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. Program Flexibility (PF) Request Apply when the facility is seeking program flexibility to regulations. The request must include justification for the program flexibility, adequate description of the alternative concept, and documentation supporting that patient care will not be compromised. The facility may request program flexibility that is intended to be emergency or routine. An approved program flexibility request is for a limited term with a start and an end date. Facilities may submit more than one application as needed. Workforce Shortage Waiver (WSW) Request Expired Apply when the facility is seeking a waiver of the 3.5 direct care service hours requirement and/or the 2.4 CNA hours requirement due to a workforce shortage of available and appropriate health care professionals and direct care givers. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. This waiver is no longer available This waiver was available from Dec 29, 2025 to Apr 30, 2026 Next Close
- Expected text content: Fill Application
- Guideline reference: Section 6: Submitting a New Waiver Application
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-application.png
- Retrieved at: 2026-06-18T20:25:37.391067+00:00

### 52. Section 6: Submitting a New Waiver Application

- Page URL: modal:new-application
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Patient Needs Waiver (PNW) Request
- Guideline reference: Section 6: Submitting a New Waiver Application
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-application.png
- Retrieved at: 2026-06-18T20:25:37.388814+00:00

### 53. Section 6: Submitting a New Waiver Application

- Page URL: modal:new-application
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Program Flexibility (PF) Request
- Guideline reference: Section 6: Submitting a New Waiver Application
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-application.png
- Retrieved at: 2026-06-18T20:25:37.388814+00:00

### 54. Section 6: Submitting a New Waiver Application

- Page URL: modal:new-application
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour My Applications 12 AD All546 Patient Needs Waiver (PNW) Request413 Program Flexibility (PF) Request118 Workforce Shortage Waiver (WSW) Request15 All Applications 546 Draft 218 Submitted 310 Reopen 0 In Review 4 Rejected 0 Approved 6 Evaluator Review 1 Manager Review 7 Revoked 0 Expired 0 Waiver ID Name Facility Type Status Created on PNW-01417-T9Z6M7 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01755-P1L3H2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01416-K6R7R1 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01415-F4F7M0 39TH AVENUE CLINICS (MAIN CLINIC) - Patient Needs Waiver 39TH AVENUE CLINICS (MAIN CLINIC) Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PFA-01752-G8Y2G2 24/7 HOME HEALTH SERVICES - Standard Waiver 24/7 HOME HEALTH SERVICES Program Flexibility (PF) Request Submitted Jun 18, 2026 PNW-01414-W9D2D5 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Submitted Jun 18, 2026 PNW-01413-V9K3H1 1 & 1 HOSPICE, INC. - Patient Needs Waiver 1 & 1 HOSPICE, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01412-S7G7V0 38 - ST. JOSEPH HOSPITAL RENAL CENTER - Patient Needs Waiver 38 - ST. JOSEPH HOSPITAL RENAL CENTER Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01411-X3K6G3 1 & 1 HOME HEALTH, INC. - Patient Needs Waiver 1 & 1 HOME HEALTH, INC. Patient Needs Waiver (PNW) Request Draft Jun 18, 2026 PNW-01410-T3F0V8 1 HEART HOSPICE AND PALLIATIVE CARE, INC. - Patient Needs Waiver 1 HEART HOSPICE AND PALLIATIVE CARE, INC. Patient Needs Waiver (PNW) Request Draft Jun 17, 2026 Rows per page 10 Page 1 of 55 Applications by Type PNW PF WSW 546 Total Applications Overview Approved Draft Evaluator Review In Review Manager Review Submitted 546 Total
- Expected text content: Workforce Shortage Waiver (WSW) Request
- Guideline reference: Section 6: Submitting a New Waiver Application
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-application.png
- Retrieved at: 2026-06-18T20:25:37.388814+00:00

### 55. Section 6: Submitting a New Waiver Application

- Page URL: modal:new-application
- Component type: text_block
- Component selector: #radix-_r_0_
- Actual text content: New Waiver Application Complete the form to submit your waiver request Waiver Type Select Location Fill Application Select Waiver Type Choose the type of waiver request that best matches your needs Patient Needs Waiver (PNW) Request Apply when the facility is seeking a waiver of the 2.4 CNA requirement to meet individual patient needs but will provide a minimum of 3.5 direct care service hours. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. Program Flexibility (PF) Request Apply when the facility is seeking program flexibility to regulations. The request must include justification for the program flexibility, adequate description of the alternative concept, and documentation supporting that patient care will not be compromised. The facility may request program flexibility that is intended to be emergency or routine. An approved program flexibility request is for a limited term with a start and an end date. Facilities may submit more than one application as needed. Workforce Shortage Waiver (WSW) Request Expired Apply when the facility is seeking a waiver of the 3.5 direct care service hours requirement and/or the 2.4 CNA hours requirement due to a workforce shortage of available and appropriate health care professionals and direct care givers. Facilities may only submit one Patient Needs Waiver and/or one Workforce Shortage Waiver application in the same year. If submitting both, only one may be approved. This waiver is no longer available This waiver was available from Dec 29, 2025 to Apr 30, 2026 Next Close
- Expected text content: Next
- Guideline reference: Section 6: Submitting a New Waiver Application
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-application.png
- Retrieved at: 2026-06-18T20:25:37.391067+00:00

### 56. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: heading
- Component selector: div > div:nth-of-type(1) > div > div:nth-of-type(1) > h1
- Actual text content: Facilities
- Expected text content: Facilities
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.559550+00:00

### 57. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: All Facilities
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 58. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: Due Soon
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 59. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: Upcoming
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 60. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: Scheduled
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 61. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: Overdue
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 62. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: No Status
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 63. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: Role
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 64. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: Type
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 65. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: Name
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 66. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: License Number
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 67. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: License Exp Date
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 68. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: Status
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 69. Section 7: Facilities

- Page URL: /dashboard/facilities
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Facilities 12 AD All Facilities 5000 Due Soon 0 Upcoming 1000 Scheduled 1000 Overdue 28 No Status 2972 Role Type Name Type License Number License Exp Date Status CALCARE HOME HEALTH INC 520 E FOOTHILL BLVD, SUITE D, POMONA 91767.0 Home Health 980001578 Jun 1, 2026 Overdue CONSTANT CARE HOME HEALTH AGENCY, INC. 1243 W GLENOAKS BLVD, SUITE A, GLENDALE 91201.0 Home Health 980001580 -- No Status SKIRBALL HOSPICE 6345 BALBOA BLVD, SUITE 315, ENCINO 91316.0 HOSPICE 980001583 -- No Status GENTLE CARE, INC. 13101 W WASHINGTON BLVD, SUITE 142, LOS ANGELES 90066.0 Home Health 550000174 -- No Status GRACE HOSPICE, INC. 1711 W TEMPLE ST, SUITE 3614, LOS ANGELES 90026.0 HOSPICE 980001586 -- No Status ACKNOWLEDGE HOME HEALTH, INC. 13624 HAWTHORNE BLVD, SUITE 210, HAWTHORNE 90250.0 Home Health 980001587 -- No Status STAR CARE HOME HEALTH, INC. 10660 WHITE OAKS AVE, SUITE 218, GRANADA HILLS 91344.0 Home Health 980001589 -- No Status ASSURANCE HOSPICE, INC. 444 E HUNTINGTON DR, SUITE 103, ARCADIA 91006.0 HOSPICE 980001596 -- No Status SUNSHINE HOME HEALTH SERVICES, INC. 4201 LONG BEACH BLVD, SUITE 412B, LONG BEACH 90807.0 Home Health 980001597 -- No Status IDEAL CARE HOME HEALTH, INC. 21021 DEVONSHIRE ST, SUITE 204, CHATSWORTH 91311.0 Home Health 980001599 -- No Status Showing 1 to 10 of 5000 results Rows per page 10 Page 1 of 500 Facilities Status Overview Due Soon Upcoming Scheduled Overdue No Status 0 750 1500 2250 3000 0 1000 1000 28 2972
- Expected text content: Facilities Status Overview
- Guideline reference: Section 7: Facilities
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Retrieved at: 2026-06-18T20:25:41.558944+00:00

### 70. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: heading
- Component selector: div > div:nth-of-type(1) > div > div:nth-of-type(1) > h1
- Actual text content: Action Items
- Expected text content: Action Items
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854336+00:00

### 71. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Action Items 12 AD Status Priority ID Name Status Priority Due Date TASK-90586 test 1 Done High 120d overdue TASK-62923 Upload Documents Done High 105d overdue TASK-32250 Action item test In Process High 111d overdue TASK-92587 Test Record - DailyStandup In Process High 110d overdue TASK-56375 Test Record - DailyStandup March 1st Done High 109d overdue TASK-61060 Upload Documents Done Low 108d overdue TASK-72133 action item 1 In Process High 97d overdue TASK-36069 action item 2 In Process Low 96d overdue TASK-24204 Test Record In Process High 111d overdue TASK-39067 Upload notes In Process Medium 108d overdue Rows per page 10 Page 1 of 2 Action Items High Low Medium 12 Total
- Expected text content: ID
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854242+00:00

### 72. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Action Items 12 AD Status Priority ID Name Status Priority Due Date TASK-90586 test 1 Done High 120d overdue TASK-62923 Upload Documents Done High 105d overdue TASK-32250 Action item test In Process High 111d overdue TASK-92587 Test Record - DailyStandup In Process High 110d overdue TASK-56375 Test Record - DailyStandup March 1st Done High 109d overdue TASK-61060 Upload Documents Done Low 108d overdue TASK-72133 action item 1 In Process High 97d overdue TASK-36069 action item 2 In Process Low 96d overdue TASK-24204 Test Record In Process High 111d overdue TASK-39067 Upload notes In Process Medium 108d overdue Rows per page 10 Page 1 of 2 Action Items High Low Medium 12 Total
- Expected text content: Name
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854242+00:00

### 73. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Action Items 12 AD Status Priority ID Name Status Priority Due Date TASK-90586 test 1 Done High 120d overdue TASK-62923 Upload Documents Done High 105d overdue TASK-32250 Action item test In Process High 111d overdue TASK-92587 Test Record - DailyStandup In Process High 110d overdue TASK-56375 Test Record - DailyStandup March 1st Done High 109d overdue TASK-61060 Upload Documents Done Low 108d overdue TASK-72133 action item 1 In Process High 97d overdue TASK-36069 action item 2 In Process Low 96d overdue TASK-24204 Test Record In Process High 111d overdue TASK-39067 Upload notes In Process Medium 108d overdue Rows per page 10 Page 1 of 2 Action Items High Low Medium 12 Total
- Expected text content: Status
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854242+00:00

### 74. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Action Items 12 AD Status Priority ID Name Status Priority Due Date TASK-90586 test 1 Done High 120d overdue TASK-62923 Upload Documents Done High 105d overdue TASK-32250 Action item test In Process High 111d overdue TASK-92587 Test Record - DailyStandup In Process High 110d overdue TASK-56375 Test Record - DailyStandup March 1st Done High 109d overdue TASK-61060 Upload Documents Done Low 108d overdue TASK-72133 action item 1 In Process High 97d overdue TASK-36069 action item 2 In Process Low 96d overdue TASK-24204 Test Record In Process High 111d overdue TASK-39067 Upload notes In Process Medium 108d overdue Rows per page 10 Page 1 of 2 Action Items High Low Medium 12 Total
- Expected text content: Priority
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854242+00:00

### 75. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Action Items 12 AD Status Priority ID Name Status Priority Due Date TASK-90586 test 1 Done High 120d overdue TASK-62923 Upload Documents Done High 105d overdue TASK-32250 Action item test In Process High 111d overdue TASK-92587 Test Record - DailyStandup In Process High 110d overdue TASK-56375 Test Record - DailyStandup March 1st Done High 109d overdue TASK-61060 Upload Documents Done Low 108d overdue TASK-72133 action item 1 In Process High 97d overdue TASK-36069 action item 2 In Process Low 96d overdue TASK-24204 Test Record In Process High 111d overdue TASK-39067 Upload notes In Process Medium 108d overdue Rows per page 10 Page 1 of 2 Action Items High Low Medium 12 Total
- Expected text content: Due Date
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854242+00:00

### 76. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Action Items 12 AD Status Priority ID Name Status Priority Due Date TASK-90586 test 1 Done High 120d overdue TASK-62923 Upload Documents Done High 105d overdue TASK-32250 Action item test In Process High 111d overdue TASK-92587 Test Record - DailyStandup In Process High 110d overdue TASK-56375 Test Record - DailyStandup March 1st Done High 109d overdue TASK-61060 Upload Documents Done Low 108d overdue TASK-72133 action item 1 In Process High 97d overdue TASK-36069 action item 2 In Process Low 96d overdue TASK-24204 Test Record In Process High 111d overdue TASK-39067 Upload notes In Process Medium 108d overdue Rows per page 10 Page 1 of 2 Action Items High Low Medium 12 Total
- Expected text content: Done
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854242+00:00

### 77. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Action Items 12 AD Status Priority ID Name Status Priority Due Date TASK-90586 test 1 Done High 120d overdue TASK-62923 Upload Documents Done High 105d overdue TASK-32250 Action item test In Process High 111d overdue TASK-92587 Test Record - DailyStandup In Process High 110d overdue TASK-56375 Test Record - DailyStandup March 1st Done High 109d overdue TASK-61060 Upload Documents Done Low 108d overdue TASK-72133 action item 1 In Process High 97d overdue TASK-36069 action item 2 In Process Low 96d overdue TASK-24204 Test Record In Process High 111d overdue TASK-39067 Upload notes In Process Medium 108d overdue Rows per page 10 Page 1 of 2 Action Items High Low Medium 12 Total
- Expected text content: In Process
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854242+00:00

### 78. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Action Items 12 AD Status Priority ID Name Status Priority Due Date TASK-90586 test 1 Done High 120d overdue TASK-62923 Upload Documents Done High 105d overdue TASK-32250 Action item test In Process High 111d overdue TASK-92587 Test Record - DailyStandup In Process High 110d overdue TASK-56375 Test Record - DailyStandup March 1st Done High 109d overdue TASK-61060 Upload Documents Done Low 108d overdue TASK-72133 action item 1 In Process High 97d overdue TASK-36069 action item 2 In Process Low 96d overdue TASK-24204 Test Record In Process High 111d overdue TASK-39067 Upload notes In Process Medium 108d overdue Rows per page 10 Page 1 of 2 Action Items High Low Medium 12 Total
- Expected text content: High
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854242+00:00

### 79. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Action Items 12 AD Status Priority ID Name Status Priority Due Date TASK-90586 test 1 Done High 120d overdue TASK-62923 Upload Documents Done High 105d overdue TASK-32250 Action item test In Process High 111d overdue TASK-92587 Test Record - DailyStandup In Process High 110d overdue TASK-56375 Test Record - DailyStandup March 1st Done High 109d overdue TASK-61060 Upload Documents Done Low 108d overdue TASK-72133 action item 1 In Process High 97d overdue TASK-36069 action item 2 In Process Low 96d overdue TASK-24204 Test Record In Process High 111d overdue TASK-39067 Upload notes In Process Medium 108d overdue Rows per page 10 Page 1 of 2 Action Items High Low Medium 12 Total
- Expected text content: Medium
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854242+00:00

### 80. Section 8: Action Items

- Page URL: /dashboard/action-items
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Action Items 12 AD Status Priority ID Name Status Priority Due Date TASK-90586 test 1 Done High 120d overdue TASK-62923 Upload Documents Done High 105d overdue TASK-32250 Action item test In Process High 111d overdue TASK-92587 Test Record - DailyStandup In Process High 110d overdue TASK-56375 Test Record - DailyStandup March 1st Done High 109d overdue TASK-61060 Upload Documents Done Low 108d overdue TASK-72133 action item 1 In Process High 97d overdue TASK-36069 action item 2 In Process Low 96d overdue TASK-24204 Test Record In Process High 111d overdue TASK-39067 Upload notes In Process Medium 108d overdue Rows per page 10 Page 1 of 2 Action Items High Low Medium 12 Total
- Expected text content: Low
- Guideline reference: Section 8: Action Items
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Retrieved at: 2026-06-18T20:25:42.854242+00:00

### 81. Section 9: User Management

- Page URL: /dashboard/user-management
- Component type: heading
- Component selector: div > div:nth-of-type(1) > div > div:nth-of-type(1) > h1
- Actual text content: User Management
- Expected text content: User Management
- Guideline reference: Section 9: User Management
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__user-management.png
- Retrieved at: 2026-06-18T20:25:44.592480+00:00

### 82. Section 9: User Management

- Page URL: /dashboard/user-management
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour User Management 12 AD Member (4) Pending Invites 18 Invite User Name Email Associated Facilities Last Updated Actions Siva Siva siddakasivareddy@gmail.com 3 2 months ago adam smiths adam.smith@gmail.com 3 4 months ago Siva reddy sivareddy103@gmail.com 3 4 months ago Partner Admin admin@firstupconsultants.com 6 4 months ago Rows per page 10 Page 1 of 1
- Expected text content: Pending Invites
- Guideline reference: Section 9: User Management
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__user-management.png
- Retrieved at: 2026-06-18T20:25:44.592375+00:00

### 83. Section 9: User Management

- Page URL: /dashboard/user-management
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour User Management 12 AD Member (4) Pending Invites 18 Invite User Name Email Associated Facilities Last Updated Actions Siva Siva siddakasivareddy@gmail.com 3 2 months ago adam smiths adam.smith@gmail.com 3 4 months ago Siva reddy sivareddy103@gmail.com 3 4 months ago Partner Admin admin@firstupconsultants.com 6 4 months ago Rows per page 10 Page 1 of 1
- Expected text content: Name
- Guideline reference: Section 9: User Management
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__user-management.png
- Retrieved at: 2026-06-18T20:25:44.592375+00:00

### 84. Section 9: User Management

- Page URL: /dashboard/user-management
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour User Management 12 AD Member (4) Pending Invites 18 Invite User Name Email Associated Facilities Last Updated Actions Siva Siva siddakasivareddy@gmail.com 3 2 months ago adam smiths adam.smith@gmail.com 3 4 months ago Siva reddy sivareddy103@gmail.com 3 4 months ago Partner Admin admin@firstupconsultants.com 6 4 months ago Rows per page 10 Page 1 of 1
- Expected text content: Email
- Guideline reference: Section 9: User Management
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__user-management.png
- Retrieved at: 2026-06-18T20:25:44.592375+00:00

### 85. Section 9: User Management

- Page URL: /dashboard/user-management
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour User Management 12 AD Member (4) Pending Invites 18 Invite User Name Email Associated Facilities Last Updated Actions Siva Siva siddakasivareddy@gmail.com 3 2 months ago adam smiths adam.smith@gmail.com 3 4 months ago Siva reddy sivareddy103@gmail.com 3 4 months ago Partner Admin admin@firstupconsultants.com 6 4 months ago Rows per page 10 Page 1 of 1
- Expected text content: Associated Facilities
- Guideline reference: Section 9: User Management
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__user-management.png
- Retrieved at: 2026-06-18T20:25:44.592375+00:00

### 86. Section 9: User Management

- Page URL: /dashboard/user-management
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour User Management 12 AD Member (4) Pending Invites 18 Invite User Name Email Associated Facilities Last Updated Actions Siva Siva siddakasivareddy@gmail.com 3 2 months ago adam smiths adam.smith@gmail.com 3 4 months ago Siva reddy sivareddy103@gmail.com 3 4 months ago Partner Admin admin@firstupconsultants.com 6 4 months ago Rows per page 10 Page 1 of 1
- Expected text content: Last Updated
- Guideline reference: Section 9: User Management
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__user-management.png
- Retrieved at: 2026-06-18T20:25:44.592375+00:00

### 87. Section 9: User Management

- Page URL: /dashboard/user-management
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour User Management 12 AD Member (4) Pending Invites 18 Invite User Name Email Associated Facilities Last Updated Actions Siva Siva siddakasivareddy@gmail.com 3 2 months ago adam smiths adam.smith@gmail.com 3 4 months ago Siva reddy sivareddy103@gmail.com 3 4 months ago Partner Admin admin@firstupconsultants.com 6 4 months ago Rows per page 10 Page 1 of 1
- Expected text content: Actions
- Guideline reference: Section 9: User Management
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__user-management.png
- Retrieved at: 2026-06-18T20:25:44.592375+00:00

### 88. Section 9: User Management

- Page URL: /dashboard/user-management
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour User Management 12 AD Member (4) Pending Invites 18 Invite User Name Email Associated Facilities Last Updated Actions Siva Siva siddakasivareddy@gmail.com 3 2 months ago adam smiths adam.smith@gmail.com 3 4 months ago Siva reddy sivareddy103@gmail.com 3 4 months ago Partner Admin admin@firstupconsultants.com 6 4 months ago Rows per page 10 Page 1 of 1
- Expected text content: Invite User
- Guideline reference: Section 9: User Management
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__user-management.png
- Retrieved at: 2026-06-18T20:25:44.592375+00:00

### 89. Section 10: Announcements

- Page URL: /dashboard/announcements
- Component type: heading
- Component selector: div > div:nth-of-type(1) > div > div:nth-of-type(1) > h1
- Actual text content: Announcements
- Expected text content: Announcements
- Guideline reference: Section 10: Announcements
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__announcements.png
- Retrieved at: 2026-06-18T20:25:46.127598+00:00

### 90. Section 10: Announcements

- Page URL: /dashboard/announcements
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026
- Expected text content: Stay up to date with important system and program updates.
- Guideline reference: Section 10: Announcements
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__announcements.png
- Retrieved at: 2026-06-18T20:25:46.127498+00:00

### 91. Section 10: Announcements

- Page URL: /dashboard/announcements
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026
- Expected text content: Expired
- Guideline reference: Section 10: Announcements
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__announcements.png
- Retrieved at: 2026-06-18T20:25:46.127498+00:00

### 92. Section 10: Announcements

- Page URL: /dashboard/announcements
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026
- Expected text content: High
- Guideline reference: Section 10: Announcements
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__announcements.png
- Retrieved at: 2026-06-18T20:25:46.127498+00:00

### 93. Section 10: Announcements

- Page URL: /dashboard/announcements
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026
- Expected text content: Medium
- Guideline reference: Section 10: Announcements
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__announcements.png
- Retrieved at: 2026-06-18T20:25:46.127498+00:00

### 94. Section 10: Announcements

- Page URL: /dashboard/announcements
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Announcements Stay up to date with important system and program updates. 12 AD Introducing Smarter Analytics Expired Medium 20.01.2026 We’re Live! Welcome to Our New Website Expired Low 20.01.2026 Scheduled Maintainance Expired High 14.01.2026 New Application is added Expired Medium 14.01.2026 Scheduled Maintenance in Progress Expired High 20.01.2026
- Expected text content: Low
- Guideline reference: Section 10: Announcements
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__announcements.png
- Retrieved at: 2026-06-18T20:25:46.127498+00:00

### 95. Section 11: Support - FAQs

- Page URL: /dashboard/faqs
- Component type: heading
- Component selector: div > div:nth-of-type(1) > div > div:nth-of-type(1) > h1
- Actual text content: FAQs
- Expected text content: FAQs
- Guideline reference: Section 11: Support - FAQs
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__faqs.png
- Retrieved at: 2026-06-18T20:25:47.248131+00:00

### 96. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: heading
- Component selector: div > div:nth-of-type(1) > div > div:nth-of-type(1) > h1
- Actual text content: Support Tickets
- Expected text content: Support Tickets
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.334840+00:00

### 97. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-012 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-011 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-010 open medium testing support ticket submission xdcf Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-009 open medium testing support ticket submission zxcfvgbhnjkm Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-008 open medium testing support ticket submission zsxdfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-007 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-006 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-005 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-004 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-003 open medium Login issue Unable to login Created 2 months ago 0 replies Updated 2 months ago View Details TICK-002 open medium Waiver Application Submission Failure While submitting a completed waiver application, the system displays an error message and prevents submission. All required fields appear to be filled. The issue occurs consistently when clicking the Submit Application button. User requests investigation into potential system or validation errors. Created 4 months ago 1 replies Updated 4 months ago View Details TICK-001 open medium Login Issue – Unable to Access Waiver Pro Portal User from CDPH is unable to log into the Waiver Pro portal. After entering valid credentials, the system either refreshes the login page or shows an authentication error. The issue started today and persists across different browsers (Chrome and Edge). User requests assistance in verifying account status and resetting access if necessary. Created 4 months ago 0 replies Updated 4 months ago View Details
- Expected text content: Track and manage your support tickets.
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.334336+00:00

### 98. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-012 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-011 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-010 open medium testing support ticket submission xdcf Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-009 open medium testing support ticket submission zxcfvgbhnjkm Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-008 open medium testing support ticket submission zsxdfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-007 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-006 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-005 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-004 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-003 open medium Login issue Unable to login Created 2 months ago 0 replies Updated 2 months ago View Details TICK-002 open medium Waiver Application Submission Failure While submitting a completed waiver application, the system displays an error message and prevents submission. All required fields appear to be filled. The issue occurs consistently when clicking the Submit Application button. User requests investigation into potential system or validation errors. Created 4 months ago 1 replies Updated 4 months ago View Details TICK-001 open medium Login Issue – Unable to Access Waiver Pro Portal User from CDPH is unable to log into the Waiver Pro portal. After entering valid credentials, the system either refreshes the login page or shows an authentication error. The issue started today and persists across different browsers (Chrome and Edge). User requests assistance in verifying account status and resetting access if necessary. Created 4 months ago 0 replies Updated 4 months ago View Details
- Expected text content: + New Ticket
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.334336+00:00

### 99. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-012 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-011 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-010 open medium testing support ticket submission xdcf Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-009 open medium testing support ticket submission zxcfvgbhnjkm Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-008 open medium testing support ticket submission zsxdfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-007 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-006 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-005 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-004 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-003 open medium Login issue Unable to login Created 2 months ago 0 replies Updated 2 months ago View Details TICK-002 open medium Waiver Application Submission Failure While submitting a completed waiver application, the system displays an error message and prevents submission. All required fields appear to be filled. The issue occurs consistently when clicking the Submit Application button. User requests investigation into potential system or validation errors. Created 4 months ago 1 replies Updated 4 months ago View Details TICK-001 open medium Login Issue – Unable to Access Waiver Pro Portal User from CDPH is unable to log into the Waiver Pro portal. After entering valid credentials, the system either refreshes the login page or shows an authentication error. The issue started today and persists across different browsers (Chrome and Edge). User requests assistance in verifying account status and resetting access if necessary. Created 4 months ago 0 replies Updated 4 months ago View Details
- Expected text content: View Details
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.334336+00:00

### 100. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-012 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-011 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-010 open medium testing support ticket submission xdcf Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-009 open medium testing support ticket submission zxcfvgbhnjkm Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-008 open medium testing support ticket submission zsxdfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-007 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-006 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-005 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-004 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-003 open medium Login issue Unable to login Created 2 months ago 0 replies Updated 2 months ago View Details TICK-002 open medium Waiver Application Submission Failure While submitting a completed waiver application, the system displays an error message and prevents submission. All required fields appear to be filled. The issue occurs consistently when clicking the Submit Application button. User requests investigation into potential system or validation errors. Created 4 months ago 1 replies Updated 4 months ago View Details TICK-001 open medium Login Issue – Unable to Access Waiver Pro Portal User from CDPH is unable to log into the Waiver Pro portal. After entering valid credentials, the system either refreshes the login page or shows an authentication error. The issue started today and persists across different browsers (Chrome and Edge). User requests assistance in verifying account status and resetting access if necessary. Created 4 months ago 0 replies Updated 4 months ago View Details
- Expected text content: Open
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.334336+00:00

### 101. Section 11: Support - Tickets

- Page URL: /dashboard/tickets
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-012 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-011 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-010 open medium testing support ticket submission xdcf Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-009 open medium testing support ticket submission zxcfvgbhnjkm Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-008 open medium testing support ticket submission zsxdfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-007 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-006 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-005 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-004 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-003 open medium Login issue Unable to login Created 2 months ago 0 replies Updated 2 months ago View Details TICK-002 open medium Waiver Application Submission Failure While submitting a completed waiver application, the system displays an error message and prevents submission. All required fields appear to be filled. The issue occurs consistently when clicking the Submit Application button. User requests investigation into potential system or validation errors. Created 4 months ago 1 replies Updated 4 months ago View Details TICK-001 open medium Login Issue – Unable to Access Waiver Pro Portal User from CDPH is unable to log into the Waiver Pro portal. After entering valid credentials, the system either refreshes the login page or shows an authentication error. The issue started today and persists across different browsers (Chrome and Edge). User requests assistance in verifying account status and resetting access if necessary. Created 4 months ago 0 replies Updated 4 months ago View Details
- Expected text content: Medium
- Guideline reference: Section 11: Support - Tickets
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Retrieved at: 2026-06-18T20:25:50.334336+00:00

### 102. Section 11: Support - Create New Support Ticket

- Page URL: modal:new-ticket
- Component type: text_block
- Component selector: #radix-_r_7_
- Actual text content: Create New Support Ticket Title * Related Application Select the waiver application this ticket is related to Category Select a category Patient Needs Waiver (PNW) Workforce Shortage Waiver (WSW) Program Flexibility Waivers Technical & System Support Compliance, Notices & Post Decision Actions Feedback and Policy Input Sub Category Select a category first Description Attachments Click to upload files Files will upload immediately Cancel Create Ticket Close
- Expected text content: Title
- Guideline reference: Section 11: Support - Create New Support Ticket
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-ticket.png
- Retrieved at: 2026-06-18T20:25:52.209994+00:00

### 103. Section 11: Support - Create New Support Ticket

- Page URL: modal:new-ticket
- Component type: text_block
- Component selector: #radix-_r_7_
- Actual text content: Create New Support Ticket Title * Related Application Select the waiver application this ticket is related to Category Select a category Patient Needs Waiver (PNW) Workforce Shortage Waiver (WSW) Program Flexibility Waivers Technical & System Support Compliance, Notices & Post Decision Actions Feedback and Policy Input Sub Category Select a category first Description Attachments Click to upload files Files will upload immediately Cancel Create Ticket Close
- Expected text content: Related Application
- Guideline reference: Section 11: Support - Create New Support Ticket
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-ticket.png
- Retrieved at: 2026-06-18T20:25:52.209994+00:00

### 104. Section 11: Support - Create New Support Ticket

- Page URL: modal:new-ticket
- Component type: text_block
- Component selector: #radix-_r_7_
- Actual text content: Create New Support Ticket Title * Related Application Select the waiver application this ticket is related to Category Select a category Patient Needs Waiver (PNW) Workforce Shortage Waiver (WSW) Program Flexibility Waivers Technical & System Support Compliance, Notices & Post Decision Actions Feedback and Policy Input Sub Category Select a category first Description Attachments Click to upload files Files will upload immediately Cancel Create Ticket Close
- Expected text content: Category
- Guideline reference: Section 11: Support - Create New Support Ticket
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-ticket.png
- Retrieved at: 2026-06-18T20:25:52.209994+00:00

### 105. Section 11: Support - Create New Support Ticket

- Page URL: modal:new-ticket
- Component type: text_block
- Component selector: #radix-_r_7_
- Actual text content: Create New Support Ticket Title * Related Application Select the waiver application this ticket is related to Category Select a category Patient Needs Waiver (PNW) Workforce Shortage Waiver (WSW) Program Flexibility Waivers Technical & System Support Compliance, Notices & Post Decision Actions Feedback and Policy Input Sub Category Select a category first Description Attachments Click to upload files Files will upload immediately Cancel Create Ticket Close
- Expected text content: Sub Category
- Guideline reference: Section 11: Support - Create New Support Ticket
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-ticket.png
- Retrieved at: 2026-06-18T20:25:52.209994+00:00

### 106. Section 11: Support - Create New Support Ticket

- Page URL: modal:new-ticket
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Support Tickets Track and manage your support tickets. + New Ticket 12 AD Status: All Priority: All TICK-026 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-025 open medium DMV DEMO TICKET TEST Created about 20 hours ago 0 replies Updated about 20 hours ago View Details TICK-024 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-023 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-022 open medium DMV DEMO TICKET TEST Created about 21 hours ago 0 replies Updated about 21 hours ago View Details TICK-021 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-020 open medium TEST ISSUE ABC Created 1 day ago 0 replies Updated 1 day ago View Details TICK-019 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-018 open medium TEST TEST Created 7 days ago 0 replies Updated 7 days ago View Details TICK-017 in-progress medium I can't login - need password reset Created 8 days ago 0 replies Updated 8 days ago View Details TICK-016 open medium Test Test description Created 21 days ago 0 replies Updated 21 days ago View Details TICK-015 open medium zsxdfcvg zsxdcfv Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-014 open medium zxecrv sedfr Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-013 open medium testing support ticke submission azsdxfcvg Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-012 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-011 open medium testing support ticket submission zsdxfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-010 open medium testing support ticket submission xdcf Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-009 open medium testing support ticket submission zxcfvgbhnjkm Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-008 open medium testing support ticket submission zsxdfc Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-007 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-006 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-005 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-004 open medium My script is not showing correctly Created about 1 month ago 0 replies Updated about 1 month ago View Details TICK-003 open medium Login issue Unable to login Created 2 months ago 0 replies Updated 2 months ago View Details TICK-002 open medium Waiver Application Submission Failure While submitting a completed waiver application, the system displays an error message and prevents submission. All required fields appear to be filled. The issue occurs consistently when clicking the Submit Application button. User requests investigation into potential system or validation errors. Created 4 months ago 1 replies Updated 4 months ago View Details TICK-001 open medium Login Issue – Unable to Access Waiver Pro Portal User from CDPH is unable to log into the Waiver Pro portal. After entering valid credentials, the system either refreshes the login page or shows an authentication error. The issue started today and persists across different browsers (Chrome and Edge). User requests assistance in verifying account status and resetting access if necessary. Created 4 months ago 0 replies Updated 4 months ago View Details
- Expected text content: Description
- Guideline reference: Section 11: Support - Create New Support Ticket
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-ticket.png
- Retrieved at: 2026-06-18T20:25:52.204498+00:00

### 107. Section 11: Support - Create New Support Ticket

- Page URL: modal:new-ticket
- Component type: text_block
- Component selector: #radix-_r_7_
- Actual text content: Create New Support Ticket Title * Related Application Select the waiver application this ticket is related to Category Select a category Patient Needs Waiver (PNW) Workforce Shortage Waiver (WSW) Program Flexibility Waivers Technical & System Support Compliance, Notices & Post Decision Actions Feedback and Policy Input Sub Category Select a category first Description Attachments Click to upload files Files will upload immediately Cancel Create Ticket Close
- Expected text content: Create Ticket
- Guideline reference: Section 11: Support - Create New Support Ticket
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\modal__new-ticket.png
- Retrieved at: 2026-06-18T20:25:52.209994+00:00

### 108. Section 11: Support - Contact

- Page URL: /dashboard/contact
- Component type: heading
- Component selector: page-text-fallback
- Actual text content: Get in touch with our support team
- Expected text content: Get in touch with our support team
- Guideline reference: Section 11: Support - Contact
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__contact.png
- Retrieved at: 2026-06-18T20:25:55.980973+00:00

### 109. Section 11: Support - Contact details

- Page URL: /dashboard/contact
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Contact Get in touch with our support team 12 AD Send us a message Name Email Subject Message Send Message Contact Information Email support@waiverpro.com Phone +1 (555) 123-4567 Address 123 Healthcare Plaza Suite 400 New York, NY 10001 Business Hours Monday - Friday: 9:00 AM - 6:00 PM EST Saturday - Sunday: Closed Quick Response We typically respond to all inquiries within 24 hours during business days. For urgent matters, please call our support line.
- Expected text content: support@waiverpro.com
- Guideline reference: Section 11: Support - Contact details
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__contact.png
- Retrieved at: 2026-06-18T20:25:53.892246+00:00

### 110. Section 11: Support - Contact details

- Page URL: /dashboard/contact
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Contact Get in touch with our support team 12 AD Send us a message Name Email Subject Message Send Message Contact Information Email support@waiverpro.com Phone +1 (555) 123-4567 Address 123 Healthcare Plaza Suite 400 New York, NY 10001 Business Hours Monday - Friday: 9:00 AM - 6:00 PM EST Saturday - Sunday: Closed Quick Response We typically respond to all inquiries within 24 hours during business days. For urgent matters, please call our support line.
- Expected text content: +1 (555) 123-4567
- Guideline reference: Section 11: Support - Contact details
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__contact.png
- Retrieved at: 2026-06-18T20:25:53.892246+00:00

### 111. Section 11: Support - Contact details

- Page URL: /dashboard/contact
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Contact Get in touch with our support team 12 AD Send us a message Name Email Subject Message Send Message Contact Information Email support@waiverpro.com Phone +1 (555) 123-4567 Address 123 Healthcare Plaza Suite 400 New York, NY 10001 Business Hours Monday - Friday: 9:00 AM - 6:00 PM EST Saturday - Sunday: Closed Quick Response We typically respond to all inquiries within 24 hours during business days. For urgent matters, please call our support line.
- Expected text content: Monday
- Guideline reference: Section 11: Support - Contact details
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__contact.png
- Retrieved at: 2026-06-18T20:25:53.892246+00:00

### 112. Section 11: Support - Contact details

- Page URL: /dashboard/contact
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Contact Get in touch with our support team 12 AD Send us a message Name Email Subject Message Send Message Contact Information Email support@waiverpro.com Phone +1 (555) 123-4567 Address 123 Healthcare Plaza Suite 400 New York, NY 10001 Business Hours Monday - Friday: 9:00 AM - 6:00 PM EST Saturday - Sunday: Closed Quick Response We typically respond to all inquiries within 24 hours during business days. For urgent matters, please call our support line.
- Expected text content: Friday
- Guideline reference: Section 11: Support - Contact details
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__contact.png
- Retrieved at: 2026-06-18T20:25:53.892246+00:00

### 113. Section 11: Support - Contact details

- Page URL: /dashboard/contact
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Contact Get in touch with our support team 12 AD Send us a message Name Email Subject Message Send Message Contact Information Email support@waiverpro.com Phone +1 (555) 123-4567 Address 123 Healthcare Plaza Suite 400 New York, NY 10001 Business Hours Monday - Friday: 9:00 AM - 6:00 PM EST Saturday - Sunday: Closed Quick Response We typically respond to all inquiries within 24 hours during business days. For urgent matters, please call our support line.
- Expected text content: 9:00 AM
- Guideline reference: Section 11: Support - Contact details
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__contact.png
- Retrieved at: 2026-06-18T20:25:53.892246+00:00

### 114. Section 11: Support - Contact details

- Page URL: /dashboard/contact
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Contact Get in touch with our support team 12 AD Send us a message Name Email Subject Message Send Message Contact Information Email support@waiverpro.com Phone +1 (555) 123-4567 Address 123 Healthcare Plaza Suite 400 New York, NY 10001 Business Hours Monday - Friday: 9:00 AM - 6:00 PM EST Saturday - Sunday: Closed Quick Response We typically respond to all inquiries within 24 hours during business days. For urgent matters, please call our support line.
- Expected text content: 6:00 PM EST
- Guideline reference: Section 11: Support - Contact details
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__contact.png
- Retrieved at: 2026-06-18T20:25:53.892246+00:00

### 115. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: heading
- Component selector: page-text-fallback
- Actual text content: Manage your account and preferences
- Expected text content: Manage your account and preferences
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.984988+00:00

### 116. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: Organisation
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 117. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: Profile Information
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 118. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: Save Changes
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 119. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: Email Notifications
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 120. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: Status Updates
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 121. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: Action Items
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 122. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: Security
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 123. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: Change Password
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 124. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: Features
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 125. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: Facilities Status Tracking
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 126. Section 12: Settings

- Page URL: /dashboard/settings
- Component type: text_block
- Component selector: #root
- Actual text content: WaiverPro Healthcare Waiver Management + New Application My Applications Facilities Action Items User Management Announcements Settings Support FAQs Tickets Contact Take a Tour Settings Manage your account and preferences 12 AD P ORGANISATION Partner Sample Profile Information First Name Last Name Email Email address cannot be changed Phone Number Save Changes Notifications Email Notifications Receive updates about your applications Status Updates Get notified when application status changes Action Items Alerts for tasks requiring your attention Security Current Password New Password Password must be at least 6 characters long Confirm New Password Change Password Features Toggle experimental or upcoming features Facilities Status Tracking Show application due dates and status on the Facilities page FAQ Assistant Chatbot Show the AI FAQ assistant. Off by default to avoid loading it on every page.
- Expected text content: FAQ Assistant Chatbot
- Guideline reference: Section 12: Settings
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\dashboard__settings.png
- Retrieved at: 2026-06-18T20:25:55.608678+00:00

### 127. Section 13: Legal - Privacy

- Page URL: /privacy
- Component type: text_block
- Component selector: #root
- Actual text content: Back to Home Privacy Policy Last updated: December 2025 1. Introduction Welcome to WaiverPro ("we," "our," or "us"). We are committed to protecting your privacy and ensuring the security of your personal information. This Privacy Policy explains how we collect, use, disclose, and safeguard your information when you use our waiver and program flexibility application management platform. By accessing or using WaiverPro, you agree to the collection and use of information in accordance with this policy. If you do not agree with our policies and practices, please do not use our service. 2. Information We Collect 2.1 Personal Information We collect information that you provide directly to us, including: Name, email address, phone number, and contact information Facility information, including facility name, address, and type Waiver and program flexibility application data Documentation and supporting materials uploaded to the platform Account credentials and authentication information Communication preferences and correspondence 2.2 Automatically Collected Information When you use WaiverPro, we automatically collect certain information, including: Log data: IP address, browser type, operating system, pages visited, and time spent on pages Device information: Device identifiers, device type, and mobile network information Usage data: How you interact with the platform, features used, and performance metrics 3. How We Use Your Information We use the information we collect for the following purposes: To provide, maintain, and improve our waiver management services To process and manage waiver and program flexibility applications To facilitate communication between facilities and regulatory authorities To send you administrative information, updates, and notifications related to your applications To respond to your inquiries, comments, and support requests To monitor and analyze usage patterns and trends to improve our platform To detect, prevent, and address technical issues, security threats, or fraudulent activity To comply with legal obligations and regulatory requirements 4. Information Sharing and Disclosure We may share your information in the following circumstances: With Regulatory Authorities: We may share application data and documentation with relevant regulatory bodies as part of the waiver review and approval process. With Service Providers: We may share information with third-party service providers who perform services on our behalf, such as hosting, data storage, and customer support. For Legal Compliance: We may disclose information if required by law, court order, or government regulation. To Protect Rights: We may share information to protect our rights, privacy, safety, or property, or that of our users or others. With Your Consent: We may share information with your explicit consent or at your direction. We do not sell, rent, or trade your personal information to third parties for their marketing purposes. 5. Data Security We implement appropriate technical and organizational security measures to protect your personal information against unauthorized access, alteration, disclosure, or destruction. These measures include: Encryption of data in transit and at rest Regular security assessments and vulnerability testing Access controls and authentication mechanisms Secure data centers with physical and environmental safeguards Employee training on data protection and privacy practices However, no method of transmission over the internet or electronic storage is 100% secure. While we strive to use commercially acceptable means to protect your information, we cannot guarantee absolute security. 6. Your Rights and Choices You have certain rights regarding your personal information, including: Access: You can request access to the personal information we hold about you Correction: You can request correction of inaccurate or incomplete information Deletion: You can request deletion of your personal information, subject to legal and contractual obligations Data Portability: You can request a copy of your data in a portable format Opt-Out: You can opt out of certain communications by following the unsubscribe instructions in our emails To exercise these rights, please contact us using the information provided in the "Contact Us" section below. 7. Data Retention We retain your personal information for as long as necessary to fulfill the purposes outlined in this Privacy Policy, unless a longer retention period is required or permitted by law. Application data and documentation may be retained in accordance with regulatory requirements and for historical record-keeping purposes. 8. Children's Privacy WaiverPro is not intended for individuals under the age of 18. We do not knowingly collect personal information from children. If we become aware that we have collected personal information from a child without parental consent, we will take steps to delete such information. 9. Changes to This Privacy Policy We may update this Privacy Policy from time to time to reflect changes in our practices or for other operational, legal, or regulatory reasons. We will notify you of any material changes by posting the new Privacy Policy on this page and updating the "Last updated" date. We encourage you to review this Privacy Policy periodically. 10. Contact Us If you have any questions, concerns, or requests regarding this Privacy Policy or our data practices, please contact us: WaiverPro Email: privacy@waiverpro.com Phone: +1 (555) 123-4567 Address: 123 Healthcare Plaza, Suite 400, New York, NY 10001
- Expected text content: Last updated: December 2025
- Guideline reference: Section 13: Legal - Privacy
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\privacy.png
- Retrieved at: 2026-06-18T20:25:19.772650+00:00

### 128. Section 13: Legal - Privacy

- Page URL: /privacy
- Component type: navigation_item
- Component selector: [data-testid="link-back-to-home"]
- Actual text content: Back to Home
- Expected text content: Back to Home
- Guideline reference: Section 13: Legal - Privacy
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\privacy.png
- Retrieved at: 2026-06-18T20:25:19.772766+00:00

### 129. Section 13: Legal - Terms

- Page URL: /terms
- Component type: text_block
- Component selector: #root
- Actual text content: Back to Home Terms of Service Last updated: December 2025 1. Acceptance of Terms By accessing or using WaiverPro ("the Service"), you agree to be bound by these Terms of Service ("Terms"). If you disagree with any part of these terms, you may not access the Service. These Terms constitute a legally binding agreement between you and WaiverPro. If you are using the Service on behalf of an organization, you represent and warrant that you have the authority to bind that organization to these Terms. 2. Description of Service WaiverPro is a web-based platform designed to facilitate the management, submission, and tracking of healthcare waiver applications and program flexibility requests. The Service provides tools for facilities to: Create and submit waiver and program flexibility applications Track application status and review progress Manage facility information and documentation Communicate with regulatory authorities Access support resources and documentation 3. User Accounts and Registration 3.1 Account Creation To use certain features of the Service, you must register for an account. You agree to: Provide accurate, current, and complete information during registration Maintain and promptly update your account information Maintain the security of your account credentials Accept responsibility for all activities that occur under your account Notify us immediately of any unauthorized use of your account 3.2 Account Eligibility You must be at least 18 years old and have the legal capacity to enter into binding agreements to use the Service. By creating an account, you represent and warrant that you meet these eligibility requirements. 4. User Responsibilities and Conduct 4.1 Acceptable Use You agree to use the Service only for lawful purposes and in accordance with these Terms. You agree not to: Violate any applicable federal, state, local, or international law or regulation Transmit any malicious code, viruses, or harmful materials Attempt to gain unauthorized access to the Service or related systems Interfere with or disrupt the Service or servers connected to the Service Use automated systems or bots to access the Service without authorization Impersonate any person or entity or misrepresent your affiliation Submit false, fraudulent, or misleading information in applications 4.2 Accurate Information You are responsible for ensuring that all information submitted through the Service, including application data and documentation, is accurate, complete, and current. Submission of false or misleading information may result in application rejection, account termination, and legal consequences. 5. Intellectual Property Rights 5.1 Service Ownership The Service and its original content, features, and functionality are owned by WaiverPro and are protected by international copyright, trademark, patent, trade secret, and other intellectual property laws. 5.2 User Content You retain ownership of any content, data, or materials you submit through the Service ("User Content"). By submitting User Content, you grant WaiverPro a non-exclusive, worldwide, royalty-free license to use, store, process, and display your User Content solely for the purpose of providing the Service, including: Transmitting User Content to regulatory authorities as part of the application process Displaying User Content to you and authorized users associated with your account Storing and backing up User Content 6. Application Processing WaiverPro provides a platform for submitting and managing waiver applications. Please note: We facilitate the submission process but do not make decisions on application approval or denial Application review, evaluation, and approval are conducted by relevant regulatory authorities Processing times and outcomes are determined solely by regulatory bodies We are not responsible for delays, rejections, or decisions made by regulatory authorities You remain responsible for ensuring applications meet all regulatory requirements 7. Fees and Payment Some features of the Service may be subject to fees. If applicable: Fees will be clearly disclosed before you incur any charges You agree to pay all fees associated with your use of paid features Fees are non-refundable unless otherwise stated or required by law We reserve the right to change fees with reasonable notice Failure to pay fees may result in suspension or termination of your access to paid features 8. Service Availability and Modifications We strive to maintain high availability of the Service but do not guarantee uninterrupted or error-free operation. The Service may be unavailable due to: Scheduled maintenance or updates Technical failures or system errors Circumstances beyond our reasonable control We reserve the right to modify, suspend, or discontinue any aspect of the Service at any time, with or without notice. We are not liable for any losses or damages resulting from such modifications, suspensions, or discontinuations. 9. Disclaimer of Warranties THE SERVICE IS PROVIDED "AS IS" AND "AS AVAILABLE" WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED. TO THE FULLEST EXTENT PERMISSIBLE BY LAW, WAIVERPRO DISCLAIMS ALL WARRANTIES, INCLUDING BUT NOT LIMITED TO: Warranties of merchantability and fitness for a particular purpose Warranties that the Service will be uninterrupted, secure, or error-free Warranties regarding the accuracy, reliability, or completeness of Service content Warranties that any defects will be corrected 10. Limitation of Liability TO THE MAXIMUM EXTENT PERMITTED BY LAW, WAIVERPRO SHALL NOT BE LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR PUNITIVE DAMAGES, INCLUDING BUT NOT LIMITED TO: Loss of profits, revenue, data, or use Business interruption or loss of business opportunities Costs of substitute services Damages arising from application rejections or regulatory decisions Our total liability for any claims arising from or related to the Service shall not exceed the amount you paid to us in the twelve (12) months preceding the claim. 11. Indemnification You agree to indemnify, defend, and hold harmless WaiverPro, its officers, directors, employees, and agents from and against any claims, liabilities, damages, losses, costs, or expenses (including reasonable attorneys' fees) arising from your use of the Service, violation of these Terms, or infringement of any rights of another party. 12. Termination We may terminate or suspend your account and access to the Service immediately, without prior notice, for any reason, including: Breach of these Terms Fraudulent or illegal activity Submission of false or misleading information Extended periods of account inactivity Upon termination, your right to use the Service will cease immediately. We may delete your account data in accordance with our data retention policies, subject to legal and regulatory requirements. 13. Governing Law and Dispute Resolution These Terms shall be governed by and construed in accordance with the laws of the State of New York, without regard to its conflict of law provisions. Any disputes arising from or related to these Terms or the Service shall be resolved through binding arbitration in accordance with the rules of the American Arbitration Association, except where prohibited by law. 14. Changes to Terms We reserve the right to modify these Terms at any time. Material changes will be notified by posting the updated Terms on this page and updating the "Last updated" date. Your continued use of the Service after such modifications constitutes acceptance of the updated Terms. If you do not agree to the modified Terms, you must stop using the Service. 15. Contact Information If you have any questions about these Terms of Service, please contact us: WaiverPro Email: legal@waiverpro.com Phone: +1 (555) 123-4567 Address: 123 Healthcare Plaza, Suite 400, New York, NY 10001
- Expected text content: Last updated: December 2025
- Guideline reference: Section 13: Legal - Terms
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\terms.png
- Retrieved at: 2026-06-18T20:25:21.215745+00:00

### 130. Section 13: Legal - Terms

- Page URL: /terms
- Component type: navigation_item
- Component selector: [data-testid="link-back-to-home"]
- Actual text content: Back to Home
- Expected text content: Back to Home
- Guideline reference: Section 13: Legal - Terms
- Discrepancy flag: false
- Discrepancy reason: Expected guideline text was found in the captured rendered UI state.
- Screenshot path: F:\CAP\outputs\screenshots\terms.png
- Retrieved at: 2026-06-18T20:25:21.215834+00:00


## Capture Coverage

### `/`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/
- Components extracted: 72
- Screenshot: F:\CAP\outputs\screenshots\landing.png
- Error: None

### `/login`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/login
- Components extracted: 19
- Screenshot: F:\CAP\outputs\screenshots\login.png
- Error: None

### `interaction:forgot-password`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/login
- Components extracted: 20
- Screenshot: F:\CAP\outputs\screenshots\interaction__forgot-password.png
- Error: None

### `/privacy`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/privacy
- Components extracted: 41
- Screenshot: F:\CAP\outputs\screenshots\privacy.png
- Error: None

### `/terms`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/terms
- Components extracted: 58
- Screenshot: F:\CAP\outputs\screenshots\terms.png
- Error: None

### `/dashboard/my-applications`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/my-applications
- Components extracted: 214
- Screenshot: F:\CAP\outputs\screenshots\dashboard__my-applications.png
- Error: None

### `modal:new-application`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/my-applications
- Components extracted: 264
- Screenshot: F:\CAP\outputs\screenshots\modal__new-application.png
- Error: None

### `/dashboard/facilities`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/facilities
- Components extracted: 173
- Screenshot: F:\CAP\outputs\screenshots\dashboard__facilities.png
- Error: None

### `/dashboard/action-items`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/action-items
- Components extracted: 157
- Screenshot: F:\CAP\outputs\screenshots\dashboard__action-items.png
- Error: None

### `/dashboard/user-management`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/user-management
- Components extracted: 97
- Screenshot: F:\CAP\outputs\screenshots\dashboard__user-management.png
- Error: None

### `/dashboard/announcements`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/announcements
- Components extracted: 90
- Screenshot: F:\CAP\outputs\screenshots\dashboard__announcements.png
- Error: None

### `/dashboard/faqs`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/faqs
- Components extracted: 73
- Screenshot: F:\CAP\outputs\screenshots\dashboard__faqs.png
- Error: None

### `/dashboard/tickets`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/tickets
- Components extracted: 428
- Screenshot: F:\CAP\outputs\screenshots\dashboard__tickets.png
- Error: None

### `modal:new-ticket`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/tickets
- Components extracted: 464
- Screenshot: F:\CAP\outputs\screenshots\modal__new-ticket.png
- Error: None

### `/dashboard/contact`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/contact
- Components extracted: 86
- Screenshot: F:\CAP\outputs\screenshots\dashboard__contact.png
- Error: None

### `/dashboard/settings`

- Status: captured
- Final URL: https://white-cliff-0bca3ed00.1.azurestaticapps.net/dashboard/settings
- Components extracted: 113
- Screenshot: F:\CAP\outputs\screenshots\dashboard__settings.png
- Error: None


## Canonical Data Files

The readable Markdown above is intentionally concise. The complete canonical records are written to:

- `data/ui_state.json` - extracted UI data with `page_url`, `component_type`, `component_selector`, `actual_text_content`, `screenshot_path`, and `retrieved_at`.
- `data/comparison_results.json` - full comparison output with all assignment-required fields.
- `data/comparison_results.jsonl` - one comparison record per line for audit/trace review.

## False-Report Controls

- A route or modal that fails to capture is marked `needs_review`, not `mismatch`.
- A mismatch is only emitted when the rendered UI state was captured successfully and the expected guideline text was not found.
- Every record includes the guideline section, screenshot path when available, timestamp, component type, selector when matched, and confidence.
