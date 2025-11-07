# DDNS Updater RFC2136

A lightweight Python tool to keep a DNS A/AAAA record in sync with the host's public IPv4/IPv6 using RFC2136 dynamic updates (TSIG supported). Designed for Linux and easy to run under systemd.

## What it does

- Fetches public IPv4/IPv6 addresses via http endpoints or local interface inspection.
- Resolves current DNS A/AAAA records and updates when desynchronized.
- Performs RFC2136 updates (supports TSIG) and can send SMTP notifications after updates.

## Quick start

```bash
# clone to /opt
git clone https://github.com/xuan25/ddns-updater-rfc2136.git /opt/ddns-updater-rfc2136
cd /opt/ddns-updater-rfc2136

# create and activate virtualenv
python3 -m venv /opt/ddns-updater-rfc2136/.venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt

# copy and edit an example config
cp config/default.ini config/DOMAIN_NAME.ini
vim config/DOMAIN_NAME.ini

# Install systemd unit
ln -s /opt/ddns-updater-rfc2136/systemd/ddns-updater-rfc2136@.service /etc/systemd/system/
systemctl daemon-reload

# enable service
systemctl enable --now 'ddns-updater-rfc2136@DOMAIN_NAME'
```

## Example configuration

```ini
# The DNS zone and record name to update
[Domain]
zone = example.com.
name = host.example.com.

# RFC2136 settings
[RFC2136]
# Target DNS server (IPv4 or IPv6 address, not a hostname)
dns_rfc2136_server = 10.1.0.1
# Target DNS port
dns_rfc2136_port = 53
# TSIG key name
dns_rfc2136_name = mykey.
# TSIG key secret
dns_rfc2136_secret = YOUR_BASE64_SECRET_HERE
# TSIG key algorithm
dns_rfc2136_algorithm = HMAC-SHA512

# Source for public IPv4 and IPv6 addresses
# - http endpoints must return the IP as plain text
# - if mode (IPv6 only) reads /proc/net/if_inet6 and returns
#     the first global IPv6 address found on any interface
[IPFetch]
ipv4_source = https://icanhazip.com/
ipv6_source = if

# SMTP settings and email notification
[Notify]
smtp_server = smtp.example.com
smtp_port = 587
smtp_security = starttls
smtp_username = user
smtp_password = secret
recipient_email = admin@example.com
sender = DDNS Updater <no-reply@example.com>
subject = DDNS update for {{name}}
body = A DDNS record update has been performed.\n\nName: {{name}}\nType: {{type}}\nContent: {{content}}\nRcode: {{rcode}}\n

# Log file path
[Logging]
log_file = /var/log/ddns_updater_rfc2136/host_example_com.log
```
