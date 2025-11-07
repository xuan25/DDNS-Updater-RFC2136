import os
from configobj import ConfigObj

class IPFetchConfig:
    
    def __init__(self, config: ConfigObj):
        self.ipv4_source = config['ipv4_source']
        self.ipv6_source = config['ipv6_source']

class RFC2136Config:

    def __init__(self, config: ConfigObj):
        self.rfc2136_server = config['dns_rfc2136_server']
        self.rfc2136_port = int(config['dns_rfc2136_port'])
        self.key_name = config['dns_rfc2136_name']
        self.key_secret = config['dns_rfc2136_secret']
        self.key_algorithm = config['dns_rfc2136_algorithm']

class NotifyConfig:

    def __init__(self, config: ConfigObj):
        self.smtp_server = config['smtp_server']
        self.smtp_port = int(config['smtp_port'])
        self.smtp_security = config['smtp_security']
        self.smtp_username = config['smtp_username']
        self.smtp_password = config['smtp_password']
        self.recipient_email = config['recipient_email']
        self.sender = config['sender']
        self.subject = config['subject']
        self.body = config['body']

class DomainConfig:
    
    def __init__(self, config: ConfigObj):
        self.domain_zone = config['zone']
        self.domain_name = config['name']

class LoggingConfig:
    
    def __init__(self, config: ConfigObj):
        self.log_file = config['log_file']

class Config(IPFetchConfig, RFC2136Config, NotifyConfig, DomainConfig, LoggingConfig):

    def __init__(self, config: ConfigObj):
        IPFetchConfig.__init__(self, config['IPFetch'])
        RFC2136Config.__init__(self, config['RFC2136'])
        NotifyConfig.__init__(self, config['Notify'])
        DomainConfig.__init__(self, config['Domain'])
        LoggingConfig.__init__(self, config['Logging'])

    @staticmethod
    def load_from_file(file_path: str):
        if os.path.exists(file_path) is False:
            raise FileNotFoundError(f'Configuration file not found: {file_path}')
        config = ConfigObj(file_path)
        return Config(config)

if __name__ == '__main__':
    config = Config.load_from_file('cn_xuan25_com.ini')
    print("IPv4 Source:", config.ipv4_source)
    print("IPv6 Source:", config.ipv6_source)
    print("DNS Server:", config.rfc2136_server)
    print("SMTP Server:", config.smtp_server)

    print("Configuration loaded successfully.")