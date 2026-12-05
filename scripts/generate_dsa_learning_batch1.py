import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESOURCE_DIR = ROOT / "resources/dsa/learning-materials"
FRONTEND_DIR = ROOT / "frontend/public/data/dsa/learning-materials"

lessons = [
    {
        "lessonId": "STRINGS_01",
        "title": "String Fundamentals",
        "difficulty": "Easy",
        "explanation": "A string is a sequence of characters. Strings are used to store and process text. Common operations include finding the length, accessing characters, and traversing the sequence. In Java, String objects are immutable; Python strings are also immutable; C strings are character arrays terminated by the null character.",
        "keyPoints": [
            "A string stores characters in a sequence.",
            "String indexing usually starts at 0.",
            "The last character is at index length - 1.",
            "Java and Python strings are immutable.",
            "C strings end with the null character '\\0'."
        ],
        "pseudocode": [
            "Read the string.",
            "Find its length.",
            "Traverse from index 0 to length - 1.",
            "Process each character."
        ],
        "example": {
            "problem": "Find the length of the given string.",
            "input": "PrepWise",
            "output": "8"
        },
        "implementations": {
            "Java": {
                "explanation": "Use the length() method to get the number of characters.",
                "code": "String text = \"PrepWise\";\\nint length = text.length();\\nSystem.out.println(length);"
            },
            "Python": {
                "explanation": "Use len() to get the number of characters.",
                "code": "text = \"PrepWise\"\\nlength = len(text)\\nprint(length)"
            },
            "C": {
                "explanation": "Use strlen() from string.h. The string must end with '\\\\0'.",
                "code": "#include <stdio.h>\\n#include <string.h>\\n\\nint main(void) {\\n    char text[] = \"PrepWise\";\\n    printf(\"%zu\\\\n\", strlen(text));\\n    return 0;\\n}"
            }
        },
        "complexity": {"time": "O(1) for stored length in Java/Python; O(N) for strlen in C", "space": "O(1) auxiliary space"},
        "commonMistakes": [
            "Accessing an index outside the string bounds.",
            "Confusing the last index with the string length.",
            "Forgetting that C strings require a terminating null character."
        ]
    },
    {
        "lessonId": "STRINGS_02",
        "title": "String Traversal and Operations",
        "difficulty": "Easy",
        "explanation": "String traversal means visiting each character one by one. Traversal is useful for counting characters, changing letter cases, checking conditions, and building a new string. Since Java and Python strings are immutable, operations that modify text create a new string.",
        "keyPoints": [
            "Use a loop to visit each character.",
            "Use the index when a character's position matters.",
            "String concatenation can create new strings.",
            "Use StringBuilder for repeated modifications in Java.",
            "Use character arrays when modifying text in C."
        ],
        "pseudocode": [
            "Read the string.",
            "Create an empty result.",
            "Visit every character.",
            "Append each character to the result.",
            "Print the result."
        ],
        "example": {
            "problem": "Reverse the given string.",
            "input": "hello",
            "output": "olleh"
        },
        "implementations": {
            "Java": {
                "explanation": "Traverse from the final index to the first and build the reversed string.",
                "code": "String text = \"hello\";\\nStringBuilder result = new StringBuilder();\\nfor (int i = text.length() - 1; i >= 0; i--) {\\n    result.append(text.charAt(i));\\n}\\nSystem.out.println(result);"
            },
            "Python": {
                "explanation": "Use slicing with a step of -1 to reverse the string.",
                "code": "text = \"hello\"\\nresult = text[::-1]\\nprint(result)"
            },
            "C": {
                "explanation": "Copy characters from the end into a new character array.",
                "code": "#include <stdio.h>\\n#include <string.h>\\n\\nint main(void) {\\n    char text[] = \"hello\";\\n    int n = (int)strlen(text);\\n    char result[100];\\n    for (int i = 0; i < n; i++) {\\n        result[i] = text[n - 1 - i];\\n    }\\n    result[n] = '\\\\0';\\n    printf(\"%s\\\\n\", result);\\n    return 0;\\n}"
            }
        },
        "complexity": {"time": "O(N)", "space": "O(N) for the reversed result"},
        "commonMistakes": [
            "Starting the reverse loop at index length instead of length - 1.",
            "Forgetting to terminate the result string in C.",
            "Repeatedly concatenating strings in a large loop when a builder or buffer is more suitable."
        ]
    },
    {
        "lessonId": "STRINGS_03",
        "title": "Character Frequency Counting",
        "difficulty": "Easy",
        "explanation": "Frequency counting determines how many times each character appears. It is useful for checking anagrams, finding repeated characters, and solving text-processing problems. A frequency array is efficient when the character set is known; a map is more flexible for a wider range of characters.",
        "keyPoints": [
            "A frequency count stores the number of occurrences.",
            "For basic ASCII characters, an array of size 256 can be used in C.",
            "A hash map supports flexible character keys.",
            "Be clear whether uppercase and lowercase letters are treated differently.",
            "Frequency counting takes linear time."
        ],
        "pseudocode": [
            "Read the string.",
            "Create a frequency structure.",
            "For every character, increase its count.",
            "Display the characters and their counts."
        ],
        "example": {
            "problem": "Count the frequency of each character in the string.",
            "input": "banana",
            "output": "b: 1, a: 3, n: 2"
        },
        "implementations": {
            "Java": {
                "explanation": "Use a HashMap to store each character and its count.",
                "code": "import java.util.*;\\n\\nString text = \"banana\";\\nMap<Character, Integer> freq = new LinkedHashMap<>();\\nfor (char ch : text.toCharArray()) {\\n    freq.put(ch, freq.getOrDefault(ch, 0) + 1);\\n}\\nfor (var entry : freq.entrySet()) {\\n    System.out.println(entry.getKey() + \": \" + entry.getValue());\\n}"
            },
            "Python": {
                "explanation": "Use a dictionary and update the count for every character.",
                "code": "text = \"banana\"\\nfreq = {}\\nfor ch in text:\\n    freq[ch] = freq.get(ch, 0) + 1\\nfor ch, count in freq.items():\\n    print(f\"{ch}: {count}\")"
            },
            "C": {
                "explanation": "Use an array of 256 counters for basic ASCII input.",
                "code": "#include <stdio.h>\\n#include <string.h>\\n\\nint main(void) {\\n    char text[] = \"banana\";\\n    int freq[256] = {0};\\n    for (int i = 0; text[i] != '\\\\0'; i++) {\\n        freq[(unsigned char)text[i]]++;\\n    }\\n    for (int i = 0; i < 256; i++) {\\n        if (freq[i] > 0) printf(\"%c: %d\\\\n\", i, freq[i]);\\n    }\\n    return 0;\\n}"
            }
        },
        "complexity": {"time": "O(N + K), where K is the character-set size when displaying counts", "space": "O(K)"},
        "commonMistakes": [
            "Treating uppercase and lowercase characters as identical without converting them.",
            "Using a character as an array index without an unsigned conversion in C.",
            "Assuming a fixed-size ASCII array handles every Unicode character."
        ]
    },
    {
        "lessonId": "STRINGS_04",
        "title": "Palindrome Checking",
        "difficulty": "Easy",
        "explanation": "A palindrome is a string that reads the same forward and backward. The two-pointer technique checks this efficiently: one pointer starts at the beginning and another at the end. Compare the characters and move both pointers towards the centre.",
        "keyPoints": [
            "A palindrome reads identically in both directions.",
            "Use left = 0 and right = length - 1.",
            "Stop when the pointers meet or cross.",
            "A mismatch means the string is not a palindrome.",
            "This approach uses constant auxiliary space."
        ],
        "pseudocode": [
            "Set left to 0 and right to length - 1.",
            "While left is less than right:",
            "If the characters differ, return false.",
            "Move left forward and right backward.",
            "If no mismatch occurs, return true."
        ],
        "example": {
            "problem": "Check whether the string is a palindrome. Compare characters exactly, including case.",
            "input": "level",
            "output": "Palindrome"
        },
        "implementations": {
            "Java": {
                "explanation": "Compare characters from both ends using two pointers.",
                "code": "static boolean isPalindrome(String s) {\\n    int left = 0, right = s.length() - 1;\\n    while (left < right) {\\n        if (s.charAt(left) != s.charAt(right)) return false;\\n        left++;\\n        right--;\\n    }\\n    return true;\\n}\\n\\nSystem.out.println(isPalindrome(\"level\") ? \"Palindrome\" : \"Not Palindrome\");"
            },
            "Python": {
                "explanation": "Use two pointers to compare matching positions from both ends.",
                "code": "def is_palindrome(s):\\n    left, right = 0, len(s) - 1\\n    while left < right:\\n        if s[left] != s[right]:\\n            return False\\n        left += 1\\n        right -= 1\\n    return True\\n\\nprint(\"Palindrome\" if is_palindrome(\"level\") else \"Not Palindrome\")"
            },
            "C": {
                "explanation": "Use two integer indexes and compare characters until they meet.",
                "code": "#include <stdio.h>\\n#include <string.h>\\n\\nint isPalindrome(const char s[]) {\\n    int left = 0, right = (int)strlen(s) - 1;\\n    while (left < right) {\\n        if (s[left] != s[right]) return 0;\\n        left++;\\n        right--;\\n    }\\n    return 1;\\n}\\n\\nint main(void) {\\n    printf(\"%s\\\\n\", isPalindrome(\"level\") ? \"Palindrome\" : \"Not Palindrome\");\\n    return 0;\\n}"
            }
        },
        "complexity": {"time": "O(N)", "space": "O(1) auxiliary space"},
        "commonMistakes": [
            "Using right = length instead of length - 1.",
            "Moving only one pointer in each iteration.",
            "Ignoring the problem's rules about spaces, punctuation, or letter case."
        ]
    },
    {
        "lessonId": "STRINGS_05",
        "title": "Naive Pattern Searching",
        "difficulty": "Medium",
        "explanation": "Pattern searching finds whether a smaller string occurs inside a larger text. The naive approach checks the pattern at every possible starting position in the text. It is simple and useful for understanding string matching before learning algorithms such as KMP.",
        "keyPoints": [
            "Text is the larger string and pattern is the string to find.",
            "Try every valid starting position.",
            "Compare pattern characters one by one.",
            "Return the first matching index, or -1 if not found.",
            "Worst-case time complexity is O(N × M)."
        ],
        "pseudocode": [
            "For each valid starting index in the text:",
            "Compare every pattern character with the corresponding text character.",
            "If all characters match, return the starting index.",
            "If no position matches, return -1."
        ],
        "example": {
            "problem": "Find the first occurrence of the pattern in the text. Use zero-based indexing.",
            "input": "text = banana, pattern = ana",
            "output": "1"
        },
        "implementations": {
            "Java": {
                "explanation": "Check each possible starting index and compare the pattern character by character.",
                "code": "static int findPattern(String text, String pattern) {\\n    int n = text.length(), m = pattern.length();\\n    for (int i = 0; i <= n - m; i++) {\\n        int j = 0;\\n        while (j < m && text.charAt(i + j) == pattern.charAt(j)) j++;\\n        if (j == m) return i;\\n    }\\n    return -1;\\n}\\n\\nSystem.out.println(findPattern(\"banana\", \"ana\"));"
            },
            "Python": {
                "explanation": "Use nested loops to test each possible starting position.",
                "code": "def find_pattern(text, pattern):\\n    n, m = len(text), len(pattern)\\n    for i in range(n - m + 1):\\n        j = 0\\n        while j < m and text[i + j] == pattern[j]:\\n            j += 1\\n        if j == m:\\n            return i\\n    return -1\\n\\nprint(find_pattern(\"banana\", \"ana\"))"
            },
            "C": {
                "explanation": "Use strlen() to get both lengths, then compare at each valid position.",
                "code": "#include <stdio.h>\\n#include <string.h>\\n\\nint findPattern(const char text[], const char pattern[]) {\\n    int n = (int)strlen(text), m = (int)strlen(pattern);\\n    for (int i = 0; i <= n - m; i++) {\\n        int j = 0;\\n        while (j < m && text[i + j] == pattern[j]) j++;\\n        if (j == m) return i;\\n    }\\n    return -1;\\n}\\n\\nint main(void) {\\n    printf(\"%d\\\\n\", findPattern(\"banana\", \"ana\"));\\n    return 0;\\n}"
            }
        },
        "complexity": {"time": "O(N × M) worst case", "space": "O(1) auxiliary space"},
        "commonMistakes": [
            "Checking starting positions beyond n - m.",
            "Returning a one-based index when zero-based indexing is required.",
            "Forgetting to handle a pattern longer than the text."
        ]
    },
    {
        "lessonId": "STRINGS_06",
        "title": "Longest Substring Without Repeating Characters",
        "difficulty": "Hard",
        "explanation": "The sliding-window technique maintains a window containing unique characters. Expand the right side one character at a time. If a repeated character appears inside the current window, move the left boundary past its previous occurrence. Track the maximum window length.",
        "keyPoints": [
            "A substring is a contiguous part of a string.",
            "Maintain a window with no repeated characters.",
            "Store the most recent index of each character.",
            "Move the left boundary only forward.",
            "The optimized approach runs in linear time."
        ],
        "pseudocode": [
            "Create a map of each character's latest index.",
            "Set left and best to 0.",
            "For each character at index right:",
            "If it was seen inside the current window, move left past its previous index.",
            "Update its latest index and update the best window length."
        ],
        "example": {
            "problem": "Find the length of the longest substring without repeating characters.",
            "input": "abcabcbb",
            "output": "3"
        },
        "implementations": {
            "Java": {
                "explanation": "Use a map of last-seen indexes and a sliding window.",
                "code": "import java.util.*;\\n\\nstatic int longestUnique(String s) {\\n    Map<Character, Integer> last = new HashMap<>();\\n    int left = 0, best = 0;\\n    for (int right = 0; right < s.length(); right++) {\\n        char ch = s.charAt(right);\\n        if (last.containsKey(ch) && last.get(ch) >= left) {\\n            left = last.get(ch) + 1;\\n        }\\n        last.put(ch, right);\\n        best = Math.max(best, right - left + 1);\\n    }\\n    return best;\\n}\\n\\nSystem.out.println(longestUnique(\"abcabcbb\"));"
            },
            "Python": {
                "explanation": "Use a dictionary to remember the latest index of each character.",
                "code": "def longest_unique(s):\\n    last = {}\\n    left = best = 0\\n    for right, ch in enumerate(s):\\n        if ch in last and last[ch] >= left:\\n            left = last[ch] + 1\\n        last[ch] = right\\n        best = max(best, right - left + 1)\\n    return best\\n\\nprint(longest_unique(\"abcabcbb\"))"
            },
            "C": {
                "explanation": "For basic ASCII input, use an array to store the latest index of each character.",
                "code": "#include <stdio.h>\\n#include <string.h>\\n\\nint longestUnique(const char s[]) {\\n    int last[256];\\n    for (int i = 0; i < 256; i++) last[i] = -1;\\n    int left = 0, best = 0;\\n    for (int right = 0; s[right] != '\\\\0'; right++) {\\n        unsigned char ch = (unsigned char)s[right];\\n        if (last[ch] >= left) left = last[ch] + 1;\\n        last[ch] = right;\\n        int length = right - left + 1;\\n        if (length > best) best = length;\\n    }\\n    return best;\\n}\\n\\nint main(void) {\\n    printf(\"%d\\\\n\", longestUnique(\"abcabcbb\"));\\n    return 0;\\n}"
            }
        },
        "complexity": {"time": "O(N) average", "space": "O(K), where K is the character set size"},
        "commonMistakes": [
            "Moving the left boundary backwards after finding a repeated character.",
            "Moving left even when the previous occurrence is outside the current window.",
            "Calculating the window length as right - left instead of right - left + 1."
        ]
    }
]

def main():
    RESOURCE_DIR.mkdir(parents=True, exist_ok=True)
    FRONTEND_DIR.mkdir(parents=True, exist_ok=True)

    data = {
        "topicId": "DSA_STRINGS",
        "topicSlug": "strings",
        "topicName": "Strings",
        "lessons": lessons
    }

    for folder in (RESOURCE_DIR, FRONTEND_DIR):
        path = folder / "strings.json"
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Created: {path}")

    print(f"Total lessons: {len(lessons)}")
    print("Languages per lesson: Java, Python, C")

if __name__ == "__main__":
    main()
