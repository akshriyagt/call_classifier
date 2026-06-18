def classify(text):

    text = text.lower()

    spam_words = ["loan", "offer", "winner", "prize"]
    important_words = ["meeting", "project", "urgent"]
    delete_words = ["advertisement", "promotion"]
    archive_words = ["old", "completed"]

    for word in spam_words:
        if word in text:
            return "Spam"

    for word in important_words:
        if word in text:
            return "Important"

    for word in delete_words:
        if word in text:
            return "Delete"

    for word in archive_words:
        if word in text:
            return "Archive"

    return "Not Spam"