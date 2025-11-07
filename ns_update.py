from typing import Optional
import dns.flags
import dns.message
import dns.name
import dns.query
import dns.rdataclass
import dns.rdatatype
import dns.tsig
import dns.tsigkeyring
import dns.update
import dns.rcode

from config import RFC2136Config
from logger import Logger

class RFC2136Updater:
    def __init__(self, config: RFC2136Config, logger: Logger):
        self.config = config
        self.logger = logger

        if self.config.key_name and self.config.key_secret and self.config.key_algorithm:
            self.keyring = dns.tsigkeyring.from_text({
                self.config.key_name: self.config.key_secret
            })
            self.algorithm = dns.name.from_text(self.config.key_algorithm)
        else:
            self.keyring = None
            self.algorithm = None

    def update_record(self, zone: str, name: str, record_type: dns.rdatatype.RdataType, ttl: int, content: str) -> Optional[dns.rcode.Rcode]:
        update = dns.update.UpdateMessage(dns.name.from_text(zone), keyring=self.keyring, keyname=self.config.key_name,
                                   keyalgorithm=self.algorithm)

        update.replace(dns.name.from_text(name), ttl, record_type, content)

        try:
            response = dns.query.tcp(update, self.config.rfc2136_server, port=self.config.rfc2136_port, timeout=10)
            rcode = response.rcode()

            if rcode == dns.rcode.NOERROR:
                self.logger.info(f"DNS record updated successfully for {name}.")
                return rcode
            else:
                self.logger.warning(f"Failed to update DNS record for {name}. RCODE: {dns.rcode.to_text(rcode)}")
                return rcode

        except Exception as ex:
            self.logger.warning(f"Exception occurred while updating DNS record for {name}.\n{ex}")
            return None