FILE_CATEGORIES = {

    "Images": [
        ".jpg", ".jpeg", ".png", ".gif",
        ".bmp", ".tiff", ".webp", ".svg", ".ico"
    ],

    "Documents": [
        ".pdf", ".doc", ".docx",
        ".txt", ".rtf", ".odt"
    ],

    "Python_Code": [
        ".py"
    ],

    "Web": [
        ".html", ".css", ".js", ".php"
    ],

    "Excel": [
        ".xls", ".xlsx", ".csv"
    ],

    "Presentations": [
        ".ppt", ".pptx"
    ],

    "Videos": [
        ".mp4", ".mkv", ".avi",
        ".mov", ".wmv", ".flv"
    ],

    "Music": [
        ".mp3", ".wav", ".aac",
        ".ogg", ".flac"
    ],

    "Archives": [
        ".zip", ".rar", ".7z",
        ".tar", ".gz"
    ],

    "Executables": [
        ".exe", ".msi", ".bat",
        ".apk"
    ]
}


def get_category(extension: str) -> str:
 
    extension = extension.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Other"

if __name__ == "__main__":

    print(get_category(".jpg"))
    print(get_category(".pdf"))
    print(get_category(".py"))
    print(get_category(".mp4"))
    print(get_category(".xyz"))