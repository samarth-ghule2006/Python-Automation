########################################################
# Application Logic
########################################################

import os

def CallModel(Prompt):
    raise NotImplementedError("External model not configured")

def GenerateReply(Prompt):
    try:
        Response = CallModel(Prompt)
        
        return Response.strip()
    
    except TimeoutError:
        return "Model unavailable"
    
def GetModelName():
    return os.getenv("APP_MODEL", "default_model")