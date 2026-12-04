"""Fictional messages for tests. Every name, address and part number is invented.

Import the ones a test needs, for example:

    from tests.sample_messages import ALL_MESSAGES, SUPPLIER_QUOTE

Each message covers one case the mail code must handle. Do not add real mail here.
"""

from datetime import UTC, datetime

from quote_inbox.message import Message

# A supplier quote in plain text. The ordinary case.
SUPPLIER_QUOTE = Message(
    id="AAMkAGZha2UtMDAx",
    internet_message_id="<quote-1187@contoso-aero.example>",
    subject="RE: RFQ 2026-1187 / TRAIN-PN-007",
    conversation_id="AAQkAGZha2UtY29udi0wMDE=",
    body_content=(
        "Hi,\n\n"
        "We have 2 EA of TRAIN-PN-007 in stock, overhauled, at USD 9,850.00 each,\n"
        "outright. Quote valid for 30 days.\n\n"
        "Best regards,\nDana\nContoso Aero Parts (fictional)\n"
    ),
    body_content_type="text",
    body_preview="Hi, We have 2 EA of TRAIN-PN-007 in stock, overhauled, at USD 9,850.00",
    sender_address="sales@contoso-aero.example",
    sender_name="Dana (Contoso Aero Parts)",
    has_attachments=False,
    received_date_time=datetime(2026, 11, 3, 9, 15, tzinfo=UTC),
)

# A customer request with an HTML body.
CUSTOMER_REQUEST_HTML = Message(
    id="AAMkAGZha2UtMDAy",
    internet_message_id="<rfq-5521@fabrikam-air.example>",
    subject="RFQ: TRAIN-PN-001 qty 2 OH",
    conversation_id="AAQkAGZha2UtY29udi0wMDI=",
    body_content=(
        "<html><body><p>Hello,</p>"
        "<p>Please quote <b>2 EA TRAIN-PN-001</b>, overhauled, outright, in USD.</p>"
        "<p>Regards,<br>Sam<br>Fabrikam Air (fictional)</p></body></html>"
    ),
    body_content_type="html",
    body_preview="Hello, Please quote 2 EA TRAIN-PN-001, overhauled, outright, in USD.",
    sender_address="purchasing@fabrikam-air.example",
    sender_name="Sam (Fabrikam Air)",
    has_attachments=False,
    received_date_time=datetime(2026, 11, 3, 10, 40, tzinfo=UTC),
)

# A second message in the same thread as SUPPLIER_QUOTE: same conversation id,
# different message ids.
SUPPLIER_FOLLOW_UP = Message(
    id="AAMkAGZha2UtMDAz",
    internet_message_id="<quote-1187-b@contoso-aero.example>",
    subject="RE: RFQ 2026-1187 / TRAIN-PN-007",
    conversation_id="AAQkAGZha2UtY29udi0wMDE=",
    body_content="Hi,\n\nThe third unit is now ready at the same price.\n\nDana\n",
    body_content_type="text",
    body_preview="Hi, The third unit is now ready at the same price. Dana",
    sender_address="sales@contoso-aero.example",
    sender_name="Dana (Contoso Aero Parts)",
    has_attachments=False,
    received_date_time=datetime(2026, 11, 5, 14, 2, tzinfo=UTC),
)

# A quote sent as a PDF attachment, with almost nothing in the body.
QUOTE_WITH_ATTACHMENT = Message(
    id="AAMkAGZha2UtMDA0",
    internet_message_id="<q-88213@northwind-spares.example>",
    subject="Quotation Q-88213",
    conversation_id="AAQkAGZha2UtY29udi0wMDM=",
    body_content="Please find our quotation attached.\n\nNorthwind Spares (fictional)\n",
    body_content_type="text",
    body_preview="Please find our quotation attached. Northwind Spares (fictional)",
    sender_address="quotes@northwind-spares.example",
    sender_name="Northwind Spares",
    has_attachments=True,
    received_date_time=datetime(2026, 11, 4, 8, 5, tzinfo=UTC),
)

# No subject and no sender name. The address is still present.
NO_SUBJECT = Message(
    id="AAMkAGZha2UtMDA1",
    internet_message_id="<a1b2c3@tailspin-mro.example>",
    subject=None,
    conversation_id="AAQkAGZha2UtY29udi0wMDQ=",
    body_content="TRAIN-PN-002, 5 EA, NE, EUR 400.00 each.\n",
    body_content_type="text",
    body_preview="TRAIN-PN-002, 5 EA, NE, EUR 400.00 each.",
    sender_address="parts@tailspin-mro.example",
    sender_name=None,
    has_attachments=False,
    received_date_time=datetime(2026, 11, 4, 16, 30, tzinfo=UTC),
)

# A request sent through a parts marketplace as a filled-in form. The email comes
# from the marketplace's system address; the buyer's details are only in the body.
# The request names no condition, and the reply is expected through a web link.
MARKETPLACE_RFQ = Message(
    id="AAMkAGZha2UtMDA3",
    internet_message_id="<rfq-PLX26K041423001@partslocator.example>",
    subject="Request for Quote PLX26K041423001 - TRAIN-PN-001",
    conversation_id="AAQkAGZha2UtY29udi0wMDY=",
    body_content=(
        "Send your quote with Quick Quote now,\n"
        "or copy this url: https://quote.partslocator.example/Authenticate?DEMO-0000-TEST\n"
        "\n"
        "Request for Quote\n"
        "To:\tDemo Broker LLC\n"
        "Alex Rivera\n"
        "100 Example Way\n"
        "Miami, FL 33100\n"
        "United States\n"
        "\n"
        "RFQ No:\tPLX26K041423001\n"
        "Priority:\tRoutine\n"
        "Quote By:\tNov-05-26 14:23PM CST(UTC-6)\n"
        "Required Delivery:\t\n"
        "From:\tFabrikam Air\n"
        "Sam Ortiz\n"
        "200 Sample Dr Suite 400\n"
        "Portland, OR 97200\n"
        "United States\n"
        "Phone: 1-503-555-0142\n"
        "Fax: 1-503-555-0143\n"
        "E-mail: purchasing@fabrikam-air.example\n"
        "\n"
        "Deliver To:\tFabrikam Air\n"
        "200 Sample Dr Suite 400\n"
        "Portland, OREGON 97200\n"
        "United States\n"
        "Buyer Comments:\tplease quote for outright purchase\n"
        "Buyer Attachments:\t\n"
        "\n"
        "Buyer's Request\n"
        "Item\tPart No. Searched\tDescription\tU/M\tQty\n"
        "01\tTRAIN-PN-001\tTRAINING WHEEL ASSY,\t\t1\n"
        "Quote Detail for Requested Part Number: TRAIN-PN-001\n"
        "Supplier Part: TRAIN-PN-001\n"
        "Description: TRAINING WHEEL ASSY\tNo Quote This Item\n"
        "Part No. /\n"
        "Alt Part No.\tSerial No.\tQty\tU/M\tCond\tPrice Type\tPrice ($)\tTrace\n"
        "TRAIN-PN-001\n"
        "No Alt. PN\t\t\t\t\tOutright\n"
        "Exchange\n"
        "\n"
        "Lead Time:\t\n"
        "Supplier Comments:\t\n"
        "Supplier Attachments:\t\n"
        "\n"
        "Note: some mail applications do not support the forms used in these RFQ\n"
        "emails. We recommend that you submit your quote by clicking the following\n"
        "link: Quick Quote,\n"
        "or copy this url: https://quote.partslocator.example/Authenticate?DEMO-0000-TEST\n"
        "\n"
        "Parts Locator Exchange (fictional)\n"
    ),
    body_content_type="text",
    body_preview="Send your quote with Quick Quote now, or copy this url: https://quote.partslocator.example",
    sender_address="DoNotReply@partslocator.example",
    sender_name="Parts Locator Exchange",
    has_attachments=False,
    received_date_time=datetime(2026, 11, 4, 20, 23, tzinfo=UTC),
)

# No sender and no body at all, as a system-generated item can be.
NO_SENDER_NO_BODY = Message(
    id="AAMkAGZha2UtMDA2",
    internet_message_id="<sys-0006@mail.example>",
    subject="Undeliverable: RFQ 2026-1190",
    conversation_id="AAQkAGZha2UtY29udi0wMDU=",
    body_content=None,
    body_content_type=None,
    body_preview=None,
    sender_address=None,
    sender_name=None,
    has_attachments=False,
    received_date_time=datetime(2026, 11, 6, 7, 55, tzinfo=UTC),
)

# In the order they were received.
ALL_MESSAGES = [
    SUPPLIER_QUOTE,
    CUSTOMER_REQUEST_HTML,
    QUOTE_WITH_ATTACHMENT,
    NO_SUBJECT,
    MARKETPLACE_RFQ,
    SUPPLIER_FOLLOW_UP,
    NO_SENDER_NO_BODY,
]
