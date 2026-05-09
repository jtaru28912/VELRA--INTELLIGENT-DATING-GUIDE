from backend.core.logger import get_logger

logger = get_logger(__name__)

RELATIONSHIP_KEYWORDS = [

    # relationships
    "boyfriend",
    "girlfriend",
    "dating",
    "relationship",
    "situationship",
    "partner",
    "ex",

    # emotional communication
    "love",
    "feelings",
    "emotion",
    "sad",
    "hurt",
    "confused",
    "mixed signals",
    "ghosting",
    "dry texting",
    "attachment",

    # texting/chat dynamics
    "text",
    "chat",
    "message",
    "reply",
    "left on read",
    "ignored",

    # conflict/emotional tension
    "argument",
    "fight",
    "conflict",
    "distance",
    "cold",
    "avoidant",
    "anxious",

    # common conversational indicators
    "hey",
    "okay",
    "sorry",
    "why are you",
    "are you",
    "miss you",
    "coming",
    "meeting",
]

BLOCKED_KEYWORDS = [

    "python",
    "javascript",
    "coding",
    "programming",
    "math",
    "physics",
    "chemistry",
    "politics",
    "religion",
    "hacking",
    "sql",
    "docker",
    "kubernetes",
    "algorithm",
]


def validate_domain(user_input: str):
    try:
        logger.info(f"Validating domain for input of length {len(user_input)}")
        text = user_input.lower()

        # -----------------------------------
        # BLOCK CLEARLY TECHNICAL INPUTS
        # -----------------------------------

        for word in BLOCKED_KEYWORDS:
            if word in text:
                logger.info(f"Blocked keyword detected: {word}")
                return "OUT_OF_SCOPE"

        # -----------------------------------
        # ALLOW RELATIONSHIP / CHAT INPUTS
        # -----------------------------------

        for word in RELATIONSHIP_KEYWORDS:
            if word in text:
                logger.info(f"Relationship keyword detected: {word}")
                return "ALLOWED"

        # -----------------------------------
        # HEURISTIC:
        # RAW CHAT DETECTION
        # -----------------------------------

        colon_count = text.count(":")

        if colon_count >= 2:
            logger.info(f"Heuristic match: {colon_count} colons found")
            return "ALLOWED"

        # -----------------------------------
        # DEFAULT
        # -----------------------------------

        return "ALLOWED"
    except Exception as e:
        logger.error(f"Error in validate_domain: {str(e)}")
        return "ALLOWED" # Default to allowed on error to avoid blocking users