from typing import Any

from pydantic import Field, create_model


def get_fields() -> Any:
    return {'runtime_parameter': (int, ...)}


field_definitions = {'x': (int, ...)}
Model = create_model('Model', **field_definitions)

Model()
# MYPY: error: Missing named argument "x" for "Model"  [call-arg]
Model(x='bad')
# MYPY: error: Argument "x" to "Model" has incompatible type "str"; expected "int"  [arg-type]
Model(y=1)
# MYPY: error: Unexpected keyword argument "y" for "Model"  [call-arg]

model = Model(x=1)
reveal_type(model.x)
# MYPY: note: Revealed type is "builtins.int"

alias_field_definitions = {'x': (int, Field(..., alias='external_x'))}
AliasModel = create_model('AliasModel', **alias_field_definitions)

AliasModel(external_x=1)
AliasModel(x=1)
# MYPY: error: Unexpected keyword argument "x" for "AliasModel"  [call-arg]

alias_model = AliasModel(external_x=1)
reveal_type(alias_model.x)
# MYPY: note: Revealed type is "builtins.int"

validation_alias_field_definitions = {'x': (int, Field(..., validation_alias='external_x'))}
ValidationAliasModel = create_model('ValidationAliasModel', **validation_alias_field_definitions)

ValidationAliasModel(external_x=1)
ValidationAliasModel(x=1)
# MYPY: error: Unexpected keyword argument "x" for "ValidationAliasModel"  [call-arg]

stale_field_definitions: Any = {'stale_parameter': (int, ...)}
stale_field_definitions = get_fields()
StaleModel = create_model('StaleModel', **stale_field_definitions)
stale_model = StaleModel(stale_parameter=1)
# MYPY: error: Unexpected keyword argument "stale_parameter" for "StaleModel"  [call-arg]
stale_parameter = stale_model.stale_parameter
# MYPY: error: "StaleModel" has no attribute "stale_parameter"  [attr-defined]

latest_field_definitions: Any = {'x': (int, ...)}
latest_field_definitions = {'y': (str, ...)}
LatestModel = create_model('LatestModel', **latest_field_definitions)
latest_model = LatestModel(y='ok')
latest_y = latest_model.y
reveal_type(latest_y)
# MYPY: note: Revealed type is "builtins.str"
