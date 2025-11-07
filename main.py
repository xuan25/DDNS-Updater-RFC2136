import argparse
import time

import dns.rdatatype
from config import Config

from dns_resolver import DNSResolver
from email_notification import EmailNotifier
from ip_fetcher import IPFetcher
from logger import Logger
from ns_update import RFC2136Updater

class DDNSUpdater:

    def __init__(self, config: Config):

        self.config = config

        self.logger = Logger(config)
        
        self.ip_fetcher = IPFetcher(config, self.logger)
        self.dns_resolver = DNSResolver(config, self.logger)
        self.rfc2136_updater = RFC2136Updater(config, self.logger)
        self.email_notifier = EmailNotifier(config, self.logger)

    def process_ipv4(self):
        self.logger.info(f"Fetching IPv4...")
        current_ipv4 = self.ip_fetcher.fetch_ipv4()
        self.logger.info(f"    IPv4: {current_ipv4}")

        self.logger.info(f"Resolving IPv4...")
        resolved_ipv4 = self.dns_resolver.resolve_ipv4()
        self.logger.info(f"    Resolved IPv4: {resolved_ipv4}")

        if current_ipv4 and current_ipv4 != resolved_ipv4:
            self.logger.info("Updating DNS record for IPv4...")
            rcode = self.rfc2136_updater.update_record(self.config.domain_zone, self.config.domain_name, dns.rdatatype.A, 1, current_ipv4)

            self.logger.info("Sending notification for IPv4...")
            self.email_notifier.send_notification(self.config.domain_name, dns.rdatatype.A, current_ipv4, rcode)

            self.logger.info("Updating complete for IPv4.")
        else:
            self.logger.info("Identical IPv4. Skip.")

    def process_ipv6(self):
        self.logger.info(f"Fetching IPv6...")
        current_ipv6 = self.ip_fetcher.fetch_ipv6()
        self.logger.info(f"    IPv6: {current_ipv6}")

        self.logger.info(f"Resolving IPv6...")
        resolved_ipv6 = self.dns_resolver.resolve_ipv6()
        self.logger.info(f"    Resolved IPv6: {resolved_ipv6}")

        if current_ipv6 and current_ipv6 != resolved_ipv6:
            self.logger.info("Updating DNS record for IPv6...")
            rcode = self.rfc2136_updater.update_record(self.config.domain_zone, self.config.domain_name, dns.rdatatype.AAAA, 1, current_ipv6)

            self.logger.info("Sending notification for IPv6...")
            self.email_notifier.send_notification(self.config.domain_name, dns.rdatatype.AAAA, current_ipv6, rcode)

            self.logger.info("Updating complete for IPv6.")
        else:
            self.logger.info("Identical IPv6. Skip.")

    def run(self):
        while True:
            self.process_ipv4()
            self.process_ipv6()

            time.sleep(30*10)

def main():
    argparser = argparse.ArgumentParser(description="DDNS Updater using RFC2136")
    argparser.add_argument("--config", default="config/default.ini", help="Path to the configuration file")
    args = argparser.parse_args()

    print(f"Loading configuration from {args.config}...")
    config = Config.load_from_file(args.config)
    print("Configuration loaded.")

    ddns_updater = DDNSUpdater(config)
    ddns_updater.run()

if __name__ == "__main__":
    main()
