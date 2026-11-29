import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.const import CONF_ID

DOMAIN = "host_command"

host_command_ns = cg.esphome_ns.namespace(DOMAIN)
HostCommand = host_command_ns.class_("HostCommand", cg.Component)

CONFIG_SCHEMA = cv.Schema(
    {cv.GenerateID(): cv.declare_id(HostCommand)}
).extend(cv.COMPONENT_SCHEMA)


async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)
