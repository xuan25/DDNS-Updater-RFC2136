import email.utils
import smtplib
from typing import Union

import dns
import dns.rcode
import dns.rdatatype

from config import Config
import smtplib
from email.message import EmailMessage

from logger import Logger

class EmailNotifier:
    def __init__(self, config: Config, logger: Logger):
        self.config = config
        self.logger = logger

    def send_notification(self, name: str, record_type: dns.rdatatype.RdataType, content: str, rcode: Union[dns.rcode.Rcode, None]):
        
        subject = self.config.subject.replace('{{name}}', name)
        content = (self.config.body.encode('utf-8').decode('unicode_escape')
            .replace('{{content}}', content)
            .replace('{{type}}', dns.rdatatype.to_text(record_type))
            .replace('{{name}}', name)
            .replace('{{rcode}}', dns.rcode.to_text(rcode) if rcode is not None else 'N/A')
            .replace('{{timestamp}}', email.utils.formatdate(localtime=True)))
        
        msg = EmailMessage()
        msg['From'] = self.config.sender
        msg['To'] = self.config.recipient_email
        msg['Subject'] = subject
        msg['Date'] = email.utils.localtime()
        msg['Message-ID'] = email.utils.make_msgid()
        msg.set_content(content)

        if rcode is not None:
            msg['X-RCODE'] = dns.rcode.to_text(rcode)

        try:
            if self.config.smtp_security == 'ssl':
                server = smtplib.SMTP_SSL(self.config.smtp_server, self.config.smtp_port)
            else:
                server = smtplib.SMTP(self.config.smtp_server, self.config.smtp_port)
                if self.config.smtp_security == 'starttls':
                    server.starttls()

            server.login(self.config.smtp_username, self.config.smtp_password)
            server.send_message(msg)
            server.quit()
            self.logger.info(f'Notification email sent to {self.config.recipient_email}.')

        except Exception as ex:
            self.logger.warning(f'Failed to send notification email.\n{ex}')