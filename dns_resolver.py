import socket
from config import DomainConfig
from logger import Logger


class DNSResolver:

    def __init__(self, domain_config: DomainConfig, logger: Logger):
        self.domain_config = domain_config
        self.logger = logger

    def resolve_ipv4(self):
        try:
            res = socket.getaddrinfo(self.domain_config.domain_name, None, socket.AF_INET)
            (family, socktype, proto, canonname, sockaddr) = res[0]
            (address, port) = sockaddr
            return address
        except Exception as ex:
            self.logger.warning(f'Cannot resolve IPv4 address.\n{ex}')
            return None
        
    def resolve_ipv6(self):
        try:
            res = socket.getaddrinfo(self.domain_config.domain_name, None, socket.AF_INET6)
            (family, socktype, proto, canonname, sockaddr) = res[0]
            (address, port, flow_info, scope_id) = sockaddr
            return address
        except Exception as ex:
            self.logger.warning(f'Cannot resolve IPv6 address.\n{ex}')
            return None