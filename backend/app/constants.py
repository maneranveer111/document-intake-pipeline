from enum import StrEnum

class Role(StrEnum):
    ADMIN = "admin"           
    REVIEWER = "reviewer"      
    UPLOADER = "uploader"      
    VIEWER = "viewer"          


class JobStatus(StrEnum):
    QUEUED = "QUEUED"                        
    OCR_DONE = "OCR_DONE"                    
    EXTRACTED = "EXTRACTED"                  
    VALIDATED = "VALIDATED"                  
    NEEDS_REVIEW = "NEEDS_REVIEW"            
    POSSIBLE_DUPLICATE = "POSSIBLE_DUPLICATE"
    APPROVED = "APPROVED"                    
    DELIVERED = "DELIVERED"                  
    FAILED = "FAILED"                        
    DELIVERY_FAILED = "DELIVERY_FAILED"      