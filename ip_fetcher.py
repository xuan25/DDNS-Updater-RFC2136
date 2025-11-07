
import ipaddress
import requests
from config import IPFetchConfig
from logger import Logger


class IPFetcher:

    def __init__(self, config: IPFetchConfig, logger: Logger):
        self.config = config
        self.logger = logger

    def fetch_ipv4(self):
        if self.config.ipv4_source == 'if':
            self.logger.warning('Fetching IPv4 from network interface is not implemented.')
            return None
        if self.config.ipv4_source.startswith('http'):
            try:
                with requests.get(self.config.ipv4_source) as r:
                    ip_addr = r.text.strip()
                return ip_addr
            except Exception as ex:
                self.logger.warning(f'Unable to fetch IPv4 address from HTTP endpoint.\n{ex}')
                return None

        self.logger.warning(f'Unknown IPv4 source method: {self.config.ipv4_source}')
        return None
        
    def fetch_ipv6(self):
        if self.config.ipv6_source == 'if':
            with open('/proc/net/if_inet6') as f:
                for line in f:
                    ipv6, netlink_id, prefix_length, scope, flags, if_name = line.split()
                    if (int(scope) == 0 and int(flags) == 0):
                        return str(ipaddress.ip_address(int(ipv6, 16)))

            self.logger.warning('Unable to fetch public IPv6 from network interface.')
            return None
        if self.config.ipv6_source.startswith('http'):
            try:
                with requests.get(self.config.ipv6_source) as r:
                    ip_addr = r.text.strip()
                return ip_addr
            except Exception as ex:
                self.logger.warning(f'Unable to fetch IPv6 address from HTTP endpoint.\n{ex}')
            return None

        self.logger.warning(f'Unknown IPv6 source method: {self.config.ipv6_source}')
        return None