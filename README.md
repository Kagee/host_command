# host_command

A external compponent for the ESPHome `host` platform. Implements an action
that runs commands. Can be used for sensors, actions etc.

Apart from the posibility to put data on STDIN as e.g. code for `bash -c`,
all commands and arguments are hard coded in the ESPHome config, for
security reasons.

`dev.yaml` loads the component from this checkout and targets ESPHome's native
host platform for development without a board.

For a fresh checkout, copy `dev-network.yaml.example` to
`dev-network.yaml` and set the MAC address, host IP address, and ports
for your machine.

From `~/src/host_command`, activate your virtual environment and run the
following. The upgrade flag also brings an existing ESPHome install up to the
latest stable release compatible with your Python version.

```bash
python -m pip install --upgrade -r requirements.txt
esphome config dev.yaml
esphome compile dev.yaml
esphome run dev.yaml
```

Use Ctrl+C to stop the native process. Run these commands inside the Linux or WSL
environment where you intend to execute host commands.
