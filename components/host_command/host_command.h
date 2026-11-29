#pragma once

#include "esphome/core/component.h"

namespace esphome::host_command {

class HostCommand : public Component {
 public:
  void dump_config() override;
};

}  // namespace esphome::host_command
