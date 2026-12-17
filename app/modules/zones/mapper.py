from app.modules.zones.schemas import ZoneCreate ,ZoneResponse ,ZoneUpdate
from app.modules.zones.models import Zone


def zone_create_to_model(schema: ZoneCreate)-> Zone:
    return Zone(**schema.model_dump())


def zone_update_to_model(schema: ZoneUpdate ,model: Zone) -> Zone:
    update_data =schema.model_dump(exclude_unset=True)
    
    for key ,value in update_data.items():
        setattr(model ,key ,value)
        
        
    return model

def zone_model_to_response(model:Zone)->ZoneResponse:
    return ZoneResponse.model_validate(model)