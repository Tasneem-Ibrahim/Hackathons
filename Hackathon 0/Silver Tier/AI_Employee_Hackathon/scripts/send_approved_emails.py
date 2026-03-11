import os
import sys
import logging
from pathlib import Path
from dotenv import load_dotenv

# Add project root to path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from backend.mcp_servers.gmail_client import GmailClient
from backend.mcp_servers.approval import consume_approval
from backend.utils.frontmatter import extract_frontmatter

# Configure logging to stdout for this script
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    stream=sys.stdout
)
logger = logging.getLogger(__name__)

def main():
    # Load configuration
    env_path = Path("config/.env")
    if env_path.exists():
        load_dotenv(env_path)
    else:
        load_dotenv()

    DEV_MODE = os.getenv("DEV_MODE", "true").lower() == "true"
    VAULT_PATH = os.getenv("VAULT_PATH", "./vault")
    
    if DEV_MODE:
        logger.warning("DEV_MODE is true. No real emails will be sent. Set DEV_MODE=false in config/.env to send.")
        return

    approved_dir = Path(VAULT_PATH) / "Approved"
    if not approved_dir.exists():
        logger.error(f"Approved directory not found: {approved_dir}")
        return

    gmail = GmailClient(
        credentials_path=os.getenv("GMAIL_CREDENTIALS_PATH", "config/credentials.json"),
        token_path=os.getenv("GMAIL_TOKEN_PATH", "config/token.json")
    )
    
    try:
        gmail.authenticate()
    except Exception as e:
        logger.error(f"Failed to authenticate with Gmail: {e}")
        return

    # Find all approved email_send files
    approved_files = list(approved_dir.glob("*.md"))
    processed_count = 0
    
    for file_path in approved_files:
        try:
            content = file_path.read_text(encoding="utf-8")
            frontmatter, body = extract_frontmatter(content)
            
            if frontmatter.get("type") == "email_send" and frontmatter.get("status") == "approved":
                to = frontmatter.get("to")
                subject = frontmatter.get("subject")
                
                if not to or not subject:
                    logger.warning(f"Skipping {file_path.name}: missing 'to' or 'subject' in frontmatter")
                    continue

                # Extract Email Content section
                if "## Email Content" in body:
                    email_body = body.split("## Email Content")[1].split("##")[0].strip()
                else:
                    email_body = body.strip()

                if not email_body:
                    logger.warning(f"Skipping {file_path.name}: empty email content")
                    continue

                logger.info(f"Sending email to {to} (Subject: {subject})...")
                
                # Perform send
                result = gmail.send_message(to, subject, email_body)
                logger.info(f"Successfully sent! Message ID: {result['message_id']}")
                
                # Consume approval (updates status to done and moves to Done/)
                consume_approval(file_path, VAULT_PATH)
                processed_count += 1
                
        except Exception as e:
            logger.exception(f"Error processing {file_path.name}: {e}")

    logger.info(f"Finished processing. Total emails sent: {processed_count}")

if __name__ == "__main__":
    main()
