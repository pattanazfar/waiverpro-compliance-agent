from __future__ import annotations

from .schema import GuidelineRule


def _rule(rule_id: str, page: str, component: str, expected: str, reference: str, strategy: str = "contains") -> GuidelineRule:
    return GuidelineRule(
        rule_id=rule_id,
        page_url=page,
        component_type=component,
        expected_text_content=expected,
        guideline_reference=reference,
        match_strategy=strategy,
    )


def _many(prefix: str, page: str, component: str, values: list[str], reference: str) -> list[GuidelineRule]:
    return [_rule(f"{prefix}-{_slug(value)}", page, component, value, reference) for value in values]


def _slug(value: str) -> str:
    return "-".join("".join(ch.lower() if ch.isalnum() else " " for ch in value).split())


GUIDELINE_RULES: list[GuidelineRule] = [
    _rule("landing-heading", "/", "heading", "Healthcare Waiver Management", "Section 2: Accessing WaiverPro - Landing Page"),
    _rule("landing-tagline", "/", "text_block", "Streamline your regulatory waiver process from submission to approval", "Section 2: Accessing WaiverPro - Landing Page"),
    _rule("landing-search", "/", "input", "Search waivers", "Section 2: Accessing WaiverPro - Search waivers", "placeholder_or_text"),
    _rule("landing-programs", "/", "text_block", "All Waiver Programs", "Section 2: Accessing WaiverPro - All Waiver Programs"),
    _rule("landing-getting-started", "/", "button", "Getting Started", "Section 2: Accessing WaiverPro - Getting Started"),
    _rule("landing-footer-copyright", "/", "text_block", "Copyright © 2025 WaiverPro", "Section 2: Accessing WaiverPro - Footer"),
    _rule("login-email", "/login", "input", "m@example.com", "Section 3: Signing In - Email field", "placeholder_or_text"),
    _rule("login-password", "/login", "input", "Password", "Section 3: Signing In - Password field", "label_or_type"),
    _rule("login-button", "/login", "button", "Login", "Section 3: Signing In - Login button"),
    _rule("login-forgot-password", "/login", "navigation_item", "Forgot your password?", "Section 3: Signing In - Password recovery"),
    _rule(
        "login-forgot-password-starts-recovery",
        "interaction:forgot-password",
        "navigation_item",
        "Forgot your password? begins password recovery",
        "Section 3: Signing In - Password recovery",
        "interaction_changes_state",
    ),
    _rule("sidebar-brand", "/dashboard/my-applications", "navigation_item", "WaiverPro", "Section 4: Application Workspace - Sidebar"),
    _rule("sidebar-label", "/dashboard/my-applications", "navigation_item", "Healthcare Waiver Management", "Section 4: Application Workspace - Sidebar"),
    _rule("sidebar-new-application", "/dashboard/my-applications", "button", "+ New Application", "Section 4: Application Workspace - Primary action"),
    *_many("sidebar", "/dashboard/my-applications", "navigation_item", ["My Applications", "Facilities", "Action Items", "User Management", "Announcements", "Settings", "FAQs", "Tickets", "Contact", "Take a Tour"], "Section 4: Application Workspace - Navigation"),
    _rule("my-applications-title", "/dashboard/my-applications", "heading", "My Applications", "Section 5: My Applications"),
    *_many("my-applications", "/dashboard/my-applications", "text_block", ["All", "Patient Needs Waiver (PNW) Request", "Program Flexibility (PF) Request", "Workforce Shortage Waiver (WSW) Request", "All Applications", "Draft", "Submitted", "Reopen", "In Review", "Rejected", "Approved", "Evaluator Review", "Manager Review", "Revoked", "Expired", "Waiver ID", "Name", "Facility", "Type", "Status", "Created on", "Applications by Type", "Applications Overview"], "Section 5: My Applications"),
    _rule("new-application-title", "modal:new-application", "heading", "Select Waiver Type", "Section 6: Submitting a New Waiver Application - Step 1"),
    *_many("new-application", "modal:new-application", "text_block", ["Waiver Type", "Select Location", "Fill Application", "Patient Needs Waiver (PNW) Request", "Program Flexibility (PF) Request", "Workforce Shortage Waiver (WSW) Request", "Next"], "Section 6: Submitting a New Waiver Application"),
    _rule("facilities-title", "/dashboard/facilities", "heading", "Facilities", "Section 7: Facilities"),
    *_many("facilities", "/dashboard/facilities", "text_block", ["All Facilities", "Due Soon", "Upcoming", "Scheduled", "Overdue", "No Status", "Role", "Type", "Name", "License Number", "License Exp Date", "Status", "Facilities Status Overview"], "Section 7: Facilities"),
    _rule("action-items-title", "/dashboard/action-items", "heading", "Action Items", "Section 8: Action Items"),
    *_many("action-items", "/dashboard/action-items", "text_block", ["ID", "Name", "Status", "Priority", "Due Date", "Done", "In Process", "High", "Medium", "Low"], "Section 8: Action Items"),
    _rule("user-management-title", "/dashboard/user-management", "heading", "User Management", "Section 9: User Management"),
    *_many("user-management", "/dashboard/user-management", "text_block", ["Members", "Pending Invites", "Name", "Email", "Associated Facilities", "Last Updated", "Actions", "Invite User"], "Section 9: User Management"),
    _rule("announcements-title", "/dashboard/announcements", "heading", "Announcements", "Section 10: Announcements"),
    *_many("announcements", "/dashboard/announcements", "text_block", ["Stay up to date with important system and program updates.", "Active", "Upcoming", "Expired", "High", "Medium", "Low"], "Section 10: Announcements"),
    _rule("faqs-title", "/dashboard/faqs", "heading", "FAQs", "Section 11: Support - FAQs"),
    _rule("tickets-title", "/dashboard/tickets", "heading", "Support Tickets", "Section 11: Support - Tickets"),
    *_many("tickets", "/dashboard/tickets", "text_block", ["Track and manage your support tickets.", "+ New Ticket", "View Details", "Open", "In Progress", "Resolved", "Closed", "High", "Medium", "Low"], "Section 11: Support - Tickets"),
    *_many("new-ticket", "modal:new-ticket", "text_block", ["Title", "Related Application", "Category", "Sub Category", "Description", "Create Ticket"], "Section 11: Support - Create New Support Ticket"),
    _rule("contact-title", "/dashboard/contact", "heading", "Get in touch with our support team", "Section 11: Support - Contact"),
    *_many("contact", "/dashboard/contact", "text_block", ["support@waiverpro.com", "+1 (555) 123-4567", "123 Healthcare Plaza, Suite 400, New York, NY 10001", "Monday", "Friday", "9:00 AM", "6:00 PM EST"], "Section 11: Support - Contact details"),
    _rule("settings-title", "/dashboard/settings", "heading", "Manage your account and preferences", "Section 12: Settings"),
    *_many("settings", "/dashboard/settings", "text_block", ["Organisation", "Profile Information", "Save Changes", "Email Notifications", "Status Updates", "Action Items", "Security", "Change Password", "Features", "Facilities Status Tracking", "FAQ Assistant Chatbot"], "Section 12: Settings"),
    _rule("privacy-last-updated", "/privacy", "text_block", "Last updated: December 2025", "Section 13: Legal - Privacy"),
    _rule("privacy-back-home", "/privacy", "navigation_item", "Back to Home", "Section 13: Legal - Privacy"),
    _rule("terms-last-updated", "/terms", "text_block", "Last updated: December 2025", "Section 13: Legal - Terms"),
    _rule("terms-back-home", "/terms", "navigation_item", "Back to Home", "Section 13: Legal - Terms"),
]


PUBLIC_ROUTES = ["/", "/login", "/privacy", "/terms"]
AUTH_ROUTES = [
    "/dashboard/my-applications",
    "/dashboard/facilities",
    "/dashboard/action-items",
    "/dashboard/user-management",
    "/dashboard/announcements",
    "/dashboard/faqs",
    "/dashboard/tickets",
    "/dashboard/contact",
    "/dashboard/settings",
]
