from fastapi import APIRouter, Request, Body, status, Path
from controllers import FuzzyConfiguratorController

router = APIRouter(prefix="/fuzzy", tags=["fuzzy"])
api_router = APIRouter(tags=["api"])

fuzzy_configurator_controller = FuzzyConfiguratorController()

@router.post(
    "/create",
    summary="Create FIS configuration",
    description="Create new fuzzy inference system configuration with name and optional second_name",
    responses={
        status.HTTP_200_OK: {
            "description": "Creating configuration FIS successfully",
            "content": {
                "application/json": {
                    "examples": {
                        "With name and second_name": {
                            "value": {
                                "message": "Configuration FIS is created",
                                "data": {
                                    "fis_id": "690c6b05f...",
                                    "key": "45jvECcn482...",
                                    "name": "Test_config",
                                    "second_name": "Test configuration"
                                }
                            }
                        }
                    }
                }
            }
        },
        status.HTTP_400_BAD_REQUEST: {
            "description": "Creating errors",
            "content": {
                "application/json": {
                    "examples": {
                        "Name is missing": {
                            "value": {
                                "message": "Field 'name' is required"
                            }
                        },
                        "Field is not string": {
                            "value": {
                                "message": "Field 'name' must be a string"
                            }
                        },
                        "Name is invalid format": {
                            "value": {
                                "message": "Field 'name' must contain only english letters, numbers and underscopes"
                            }
                        }
                    }
                }
            }
        }
    }
)
async def create(request: Request, body: dict = Body(..., example={
    "name": "Test_configuration",
    "second_name": "Тестовая конфигурация"
})):
    return await fuzzy_configurator_controller.create(request, body)


@router.delete(
    "/{fis_id}",
    summary="Delete FIS configuration", 
    description="Permanently delete a fuzzy inference system configuration by ID",
    responses={
        status.HTTP_200_OK: {
            "description": "Configuration deleted successfully",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Configuration FIS is deleted successfully"
                    }
                }
            }
        },
        status.HTTP_404_NOT_FOUND: {
            "description": "Configuration not found", 
            "content": {
                "application/json": {
                    "example": {
                        "message": "FIS configuration not found"
                    }
                }
            }
        },
        status.HTTP_403_FORBIDDEN: {
            "description": "Access denied", 
            "content": {
                "application/json": {
                    "example": {
                        "message": "You don't have permission to delete this configuration"
                    }
                }
            }
        }
    }
)
async def delete(request: Request, fis_id: str = Path(..., example="690c6b05f3a169b4df5352cd")):
    return await fuzzy_configurator_controller.delete(request, fis_id)

@router.get(
    "/{fis_id}"
)
async def get_one(request: Request, fis_id):
    return await fuzzy_configurator_controller.get_one(request, fis_id)

@router.patch(
    "/{fis_id}"
)
async def patch_config(request: Request, fis_id):
    return await fuzzy_configurator_controller.patch_config(request, fis_id)

@router.post(
    "/{fis_id}/variable/create"
)
async def add_variable(request: Request, fis_id):
    return await fuzzy_configurator_controller.add_variable(request, fis_id)

@router.get(
    "/{fis_id}/variable/{variable_name}"
)
async def get_variable(request: Request, fis_id, variable_name):
    return await fuzzy_configurator_controller.get_variable(request, fis_id, variable_name)

@router.patch(
    "/{fis_id}/variable/{variable_name}"
)
async def patch_variable(request: Request, fis_id, variable_name):
    return await fuzzy_configurator_controller.patch_variable(request, fis_id, variable_name)

@router.post(
    "/{fis_id}/variable/{variable}/term/create"
)
async def add_term(request: Request, fis_id: str, variable: str):
    return await fuzzy_configurator_controller.add_term(request, fis_id, variable)

@router.patch(
    "/{fis_id}/variable/{variable}/term/{term}"
)
async def patch_term(request: Request, fis_id: str, variable: str, term: str):
    return await fuzzy_configurator_controller.patch_term(request, fis_id, variable, term)

@router.post(
    "/{fis_id}/variable/{variable}/terms"
)
async def reorder_terms(request: Request, fis_id: str, variable: str):
    return await fuzzy_configurator_controller.reorder_terms(request, fis_id, variable)

@router.delete(
    "/{fis_id}/{variable}/{term}/delete"
)
async def remove_term(request: Request, fis_id: str, variable: str, term: str):
    return await fuzzy_configurator_controller.remove_term(request, fis_id, variable, term)

@router.delete(
    "/{fis_id}/{variable}/delete"
)
async def remove_variable(request: Request, fis_id: str, variable: str):
    return await fuzzy_configurator_controller.remove_variable(request, fis_id, variable)

@router.post(
    "/{fis_id}/fit"
)
async def fit_fis(request: Request, fis_id: str):
    return await fuzzy_configurator_controller.fit_fis(request, fis_id)


@api_router.post(
    "/api/evaluate"
)
async def evaluate(request: Request):
    return await fuzzy_configurator_controller.get_result(request)