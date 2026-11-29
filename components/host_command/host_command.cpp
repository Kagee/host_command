#include "host_command.h"
#include "esphome/core/log.h"

namespace esphome::host_command {

static const char *const TAG = "host_command";

void HostCommand::dump_config() { ESP_LOGCONFIG(TAG, "Host Command"); }

}  // namespace esphome::host_command
