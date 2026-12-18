from typing import Optional
from pydantic import BaseModel


class ComplaintCase(BaseModel):

    customer_name: Optional[str] = None

    email: Optional[str] = None

    phone_number: Optional[str] = None

    complaint_category: Optional[str] = None

    issue_description: Optional[str] = None

    resolution_provided: Optional[str] = None

    complaint: bool = False

    escalation_required: bool = False

    supporting_document_available: bool = False

    overall_case_status: Optional[str] = None