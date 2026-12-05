import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESOURCE = ROOT / "resources/dsa/learning-materials"
PUBLIC = ROOT / "frontend/public/data/dsa/learning-materials"

def lesson(topic, number, title, difficulty, explanation, points, pseudo,
           problem, inp, out, java, python, c, time, space, mistakes):
    return {
        "lessonId": f"{topic.upper()}_{number:02d}",
        "title": title,
        "sequence": number,
        "difficulty": difficulty,
        "explanation": explanation,
        "keyPoints": points,
        "pseudocode": pseudo,
        "example": {"problem": problem, "input": inp, "output": out},
        "implementations": {
            "Java": {"explanation": "Java implementation of the algorithm.", "code": java},
            "Python": {"explanation": "Python implementation of the algorithm.", "code": python},
            "C": {"explanation": "C implementation of the algorithm.", "code": c}
        },
        "complexity": {"time": time, "space": space},
        "commonMistakes": mistakes
    }

S = []

# SEARCHING: 6 lessons

S.append(lesson("searching", 1, "Linear Search", "Easy",
    "Linear search checks each element one by one until the target is found or the array ends. It works on both sorted and unsorted arrays.",
    ["Start from index 0.", "Compare each element with the target.", "Return the index when found.", "Return -1 when the target is absent.", "No sorting is required."],
    ["Read the array and target.", "Visit each element from left to right.", "If an element equals the target, return its index.", "If the loop ends, return -1."],
    "Find the index of target 7.", "[4, 7, 2, 9], target = 7", "1",
    "static int search(int[] a, int target) { for (int i=0;i<a.length;i++) if (a[i]==target) return i; return -1; }",
    "def search(a, target):\n    for i, value in enumerate(a):\n        if value == target:\n            return i\n    return -1",
    "int search(int a[], int n, int target) { for (int i=0;i<n;i++) if (a[i]==target) return i; return -1; }",
    "O(N)", "O(1)", ["Returning the element instead of its index.", "Forgetting to return -1 when the target is absent."]))

S.append(lesson("searching", 2, "Binary Search", "Easy",
    "Binary search repeatedly divides a sorted search range into two halves. It compares the middle element with the target and discards the half that cannot contain the target.",
    ["The array must be sorted.", "Calculate the middle index.", "Discard one half after each comparison.", "Continue until found or the range becomes empty.", "Runs in logarithmic time."],
    ["Set low = 0 and high = n - 1.", "While low <= high, calculate mid.", "If a[mid] equals target, return mid.", "If a[mid] is smaller, move low to mid + 1.", "Otherwise move high to mid - 1."],
    "Find 7 in a sorted array.", "[1, 3, 5, 7, 9], target = 7", "3",
    "static int search(int[] a, int target) { int l=0,r=a.length-1; while(l<=r) { int m=l+(r-l)/2; if(a[m]==target)return m; if(a[m]<target)l=m+1; else r=m-1; } return -1; }",
    "def search(a, target):\n    low, high = 0, len(a)-1\n    while low <= high:\n        mid = low + (high-low)//2\n        if a[mid] == target: return mid\n        if a[mid] < target: low = mid+1\n        else: high = mid-1\n    return -1",
    "int search(int a[], int n, int target) { int l=0,r=n-1; while(l<=r) { int m=l+(r-l)/2; if(a[m]==target)return m; if(a[m]<target)l=m+1; else r=m-1; } return -1; }",
    "O(log N)", "O(1)", ["Applying binary search to an unsorted array.", "Using low < high instead of low <= high.", "Updating high or low incorrectly."]))

S.append(lesson("searching", 3, "First and Last Occurrence", "Medium",
    "In a sorted array with duplicates, modified binary search can find the first and last positions of a target. When a match is found, continue searching towards the required boundary.",
    ["Requires a sorted array.", "First occurrence searches the left side after a match.", "Last occurrence searches the right side after a match.", "Duplicates may appear at several positions.", "Each search takes O(log N)."],
    ["Run binary search.", "When target is found, save its index.", "For first occurrence, continue in the left half.", "For last occurrence, continue in the right half.", "Return -1 if no match exists."],
    "Find the first and last positions of 2.", "[1, 2, 2, 2, 4], target = 2", "First = 1, Last = 3",
    "static int bound(int[] a,int x,boolean first) { int l=0,r=a.length-1,ans=-1; while(l<=r) { int m=l+(r-l)/2; if(a[m]==x) { ans=m; if(first)r=m-1; else l=m+1; } else if(a[m]<x)l=m+1; else r=m-1; } return ans; }",
    "def bound(a, x, first):\n    low, high, ans = 0, len(a)-1, -1\n    while low <= high:\n        mid = (low+high)//2\n        if a[mid] == x:\n            ans = mid\n            if first: high = mid-1\n            else: low = mid+1\n        elif a[mid] < x: low = mid+1\n        else: high = mid-1\n    return ans",
    "int bound(int a[],int n,int x,int first) { int l=0,r=n-1,ans=-1; while(l<=r) { int m=l+(r-l)/2; if(a[m]==x) { ans=m; if(first)r=m-1; else l=m+1; } else if(a[m]<x)l=m+1; else r=m-1; } return ans; }",
    "O(log N) per occurrence search", "O(1)", ["Stopping at the first match.", "Forgetting to save the current matching index.", "Using the wrong half after a match."]))

S.append(lesson("searching", 4, "Search in a Rotated Sorted Array", "Medium",
    "A sorted array may be rotated around a pivot. At least one half of the current binary-search range remains sorted. Identify that half and check whether the target lies inside it.",
    ["The array is originally sorted and rotated.", "At least one half is sorted.", "Identify the sorted half using its boundary values.", "Keep the half that can contain the target.", "This version assumes distinct values."],
    ["Set low and high.", "Calculate mid.", "If mid contains target, return mid.", "Check whether the left half is sorted.", "Keep the half containing target and discard the other.", "Return -1 if absent."],
    "Search for 0 in a rotated array.", "[4, 5, 6, 7, 0, 1, 2], target = 0", "4",
    "static int search(int[] a,int x) { int l=0,r=a.length-1; while(l<=r) { int m=l+(r-l)/2; if(a[m]==x)return m; if(a[l]<=a[m]) { if(a[l]<=x && x<a[m])r=m-1; else l=m+1; } else { if(a[m]<x && x<=a[r])l=m+1; else r=m-1; } } return -1; }",
    "def search(a, x):\n    l, r = 0, len(a)-1\n    while l <= r:\n        m = (l+r)//2\n        if a[m] == x: return m\n        if a[l] <= a[m]:\n            if a[l] <= x < a[m]: r = m-1\n            else: l = m+1\n        else:\n            if a[m] < x <= a[r]: l = m+1\n            else: r = m-1\n    return -1",
    "int search(int a[],int n,int x) { int l=0,r=n-1; while(l<=r) { int m=l+(r-l)/2; if(a[m]==x)return m; if(a[l]<=a[m]) { if(a[l]<=x && x<a[m])r=m-1; else l=m+1; } else { if(a[m]<x && x<=a[r])l=m+1; else r=m-1; } } return -1; }",
    "O(log N)", "O(1)", ["Assuming both halves are always sorted.", "Keeping the wrong half.", "Ignoring that this implementation assumes distinct values."]))

S.append(lesson("searching", 5, "Search Insert Position", "Easy",
    "Search insert position finds the index where a target exists or should be inserted to keep a sorted array in ascending order. Binary search can find this position without physically inserting the value.",
    ["Input array must be sorted.", "Return the existing index if found.", "Otherwise return the insertion index.", "The insertion index is the lower-bound position.", "No array modification is required."],
    ["Set low = 0 and high = n.", "While low < high, calculate mid.", "If a[mid] is smaller than target, move low right.", "Otherwise move high to mid.", "Return low."],
    "Find the insertion position of 5.", "[1, 3, 6, 8], target = 5", "2",
    "static int insertPosition(int[] a,int x) { int l=0,r=a.length; while(l<r) { int m=l+(r-l)/2; if(a[m]<x)l=m+1; else r=m; } return l; }",
    "def insert_position(a, x):\n    l, r = 0, len(a)\n    while l < r:\n        m = (l+r)//2\n        if a[m] < x: l = m+1\n        else: r = m\n    return l",
    "int insertPosition(int a[],int n,int x) { int l=0,r=n; while(l<r) { int m=l+(r-l)/2; if(a[m]<x)l=m+1; else r=m; } return l; }",
    "O(log N)", "O(1)", ["Using high = n - 1 instead of n for this lower-bound version.", "Returning -1 when the target is absent.", "Forgetting that insertion can be at index n."]))

S.append(lesson("searching", 6, "Peak Element", "Medium",
    "A peak element is greater than its neighbouring elements. Binary search can find a peak by comparing the middle element with the element to its right. If the right neighbour is greater, a peak exists to the right; otherwise one exists at or to the left.",
    ["A peak is greater than its neighbours.", "An endpoint has only one neighbour.", "Compare the middle element with its right neighbour.", "Move towards the side that rises.", "This approach finds a peak in logarithmic time."],
    ["Set low = 0 and high = n - 1.", "While low < high, calculate mid.", "If a[mid] < a[mid + 1], move low to mid + 1.", "Otherwise move high to mid.", "Return low."],
    "Find any peak index.", "[1, 2, 3, 1]", "2",
    "static int peak(int[] a) { int l=0,r=a.length-1; while(l<r) { int m=l+(r-l)/2; if(a[m]<a[m+1])l=m+1; else r=m; } return l; }",
    "def peak(a):\n    l, r = 0, len(a)-1\n    while l < r:\n        m = (l+r)//2\n        if a[m] < a[m+1]: l = m+1\n        else: r = m\n    return l",
    "int peak(int a[],int n) { int l=0,r=n-1; while(l<r) { int m=l+(r-l)/2; if(a[m]<a[m+1])l=m+1; else r=m; } return l; }",
    "O(log N)", "O(1)", ["Accessing a[mid + 1] when mid is already the last index.", "Assuming the peak must be the global maximum.", "Using an incorrect loop condition."]))

# SORTING: 6 lessons

S.append(lesson("sorting", 1, "Bubble Sort", "Easy",
    "Bubble sort repeatedly compares adjacent elements and swaps them if they are in the wrong order. After each pass, the largest unsorted element reaches its correct position at the end.",
    ["Compare adjacent elements.", "Swap when the left element is greater.", "Each pass places one maximum element.", "An already sorted check can stop early.", "Useful for learning, not efficient for large inputs."],
    ["Repeat passes through the unsorted part.", "Compare adjacent values.", "Swap out-of-order values.", "Stop early if no swap occurred."],
    "Sort the array in ascending order.", "[5, 1, 4, 2]", "[1, 2, 4, 5]",
    "static void sort(int[] a) { for(int i=0;i<a.length-1;i++) { boolean swapped=false; for(int j=0;j<a.length-1-i;j++) if(a[j]>a[j+1]) { int t=a[j];a[j]=a[j+1];a[j+1]=t;swapped=true; } if(!swapped)break; } }",
    "def sort(a):\n    a = a[:]\n    for i in range(len(a)-1):\n        swapped = False\n        for j in range(len(a)-1-i):\n            if a[j] > a[j+1]:\n                a[j], a[j+1] = a[j+1], a[j]\n                swapped = True\n        if not swapped: break\n    return a",
    "void sort(int a[],int n) { for(int i=0;i<n-1;i++) { int swapped=0; for(int j=0;j<n-1-i;j++) if(a[j]>a[j+1]) { int t=a[j];a[j]=a[j+1];a[j+1]=t;swapped=1; } if(!swapped)break; } }",
    "O(N^2) worst case; O(N) best case with early exit", "O(1) auxiliary space", ["Forgetting to reduce the inner loop range.", "Using >= when stability for equal values matters.", "Not stopping after a swap-free pass."]))

S.append(lesson("sorting", 2, "Selection Sort", "Easy",
    "Selection sort repeatedly selects the smallest element from the unsorted portion and swaps it into the first unsorted position. The sorted portion grows from left to right.",
    ["Find the minimum in the unsorted part.", "Swap it with the first unsorted element.", "The sorted portion grows after every pass.", "It performs O(N^2) comparisons.", "It generally performs fewer swaps than bubble sort."],
    ["For each position i, assume it is the minimum.", "Scan the remaining elements.", "Update the minimum index when a smaller value appears.", "Swap the minimum with position i."],
    "Sort the array in ascending order.", "[64, 25, 12, 22]", "[12, 22, 25, 64]",
    "static void sort(int[] a) { for(int i=0;i<a.length-1;i++) { int min=i; for(int j=i+1;j<a.length;j++) if(a[j]<a[min])min=j; int t=a[i];a[i]=a[min];a[min]=t; } }",
    "def sort(a):\n    a = a[:]\n    for i in range(len(a)-1):\n        m = i\n        for j in range(i+1, len(a)):\n            if a[j] < a[m]: m = j\n        a[i], a[m] = a[m], a[i]\n    return a",
    "void sort(int a[],int n) { for(int i=0;i<n-1;i++) { int min=i; for(int j=i+1;j<n;j++) if(a[j]<a[min])min=j; int t=a[i];a[i]=a[min];a[min]=t; } }",
    "O(N^2)", "O(1) auxiliary space", ["Swapping every time a smaller element is found instead of after the scan.", "Starting the inner loop at i instead of i + 1.", "Assuming selection sort is stable."]))

S.append(lesson("sorting", 3, "Insertion Sort", "Easy",
    "Insertion sort builds a sorted portion one element at a time. It takes the next element, shifts larger elements to the right, and inserts the element into its correct position.",
    ["The first element is treated as sorted.", "Pick the next element as the key.", "Shift larger elements one position right.", "Insert the key into the empty position.", "Efficient for small or nearly sorted arrays."],
    ["Start from index 1.", "Store the current element as key.", "Shift larger previous elements right.", "Place key at the correct position.", "Repeat until the array is sorted."],
    "Sort the array in ascending order.", "[5, 2, 4, 1]", "[1, 2, 4, 5]",
    "static void sort(int[] a) { for(int i=1;i<a.length;i++) { int key=a[i],j=i-1; while(j>=0 && a[j]>key) { a[j+1]=a[j];j--; } a[j+1]=key; } }",
    "def sort(a):\n    a = a[:]\n    for i in range(1, len(a)):\n        key = a[i]\n        j = i-1\n        while j >= 0 and a[j] > key:\n            a[j+1] = a[j]\n            j -= 1\n        a[j+1] = key\n    return a",
    "void sort(int a[],int n) { for(int i=1;i<n;i++) { int key=a[i],j=i-1; while(j>=0 && a[j]>key) { a[j+1]=a[j];j--; } a[j+1]=key; } }",
    "O(N^2) worst case; O(N) best case", "O(1) auxiliary space", ["Forgetting to place the key after shifting.", "Using j > 0 instead of j >= 0.", "Swapping repeatedly instead of shifting."]))

S.append(lesson("sorting", 4, "Merge Sort", "Medium",
    "Merge sort uses divide and conquer. It divides the array into smaller halves, recursively sorts them, and merges the sorted halves into one sorted array.",
    ["Divide the array into two halves.", "Recursively sort both halves.", "Merge the sorted halves.", "The algorithm is stable when equal elements are merged carefully.", "It requires extra memory for merging."],
    ["If the range has one element, return.", "Find the middle index.", "Sort the left half.", "Sort the right half.", "Merge both sorted halves."],
    "Sort the array in ascending order.", "[38, 27, 43, 3]", "[3, 27, 38, 43]",
    "static void mergeSort(int[] a,int l,int r) { if(l>=r)return; int m=l+(r-l)/2; mergeSort(a,l,m); mergeSort(a,m+1,r); int[] t=new int[r-l+1]; int i=l,j=m+1,k=0; while(i<=m && j<=r)t[k++]=a[i]<=a[j]?a[i++]:a[j++]; while(i<=m)t[k++]=a[i++]; while(j<=r)t[k++]=a[j++]; for(i=0;i<t.length;i++)a[l+i]=t[i]; }",
    "def merge_sort(a):\n    if len(a) <= 1: return a\n    m = len(a)//2\n    left, right = merge_sort(a[:m]), merge_sort(a[m:])\n    result = []\n    i = j = 0\n    while i < len(left) and j < len(right):\n        if left[i] <= right[j]: result.append(left[i]); i += 1\n        else: result.append(right[j]); j += 1\n    return result + left[i:] + right[j:]",
    "void mergeSort(int a[],int l,int r) { if(l>=r)return; int m=l+(r-l)/2; mergeSort(a,l,m); mergeSort(a,m+1,r); int n=r-l+1,t[n],i=l,j=m+1,k=0; while(i<=m && j<=r)t[k++]=a[i]<=a[j]?a[i++]:a[j++]; while(i<=m)t[k++]=a[i++]; while(j<=r)t[k++]=a[j++]; for(i=0;i<n;i++)a[l+i]=t[i]; }",
    "O(N log N)", "O(N) auxiliary space", ["Incorrectly calculating the middle index.", "Forgetting to copy remaining elements during merge.", "Overlapping the left and right ranges."]))

S.append(lesson("sorting", 5, "Quick Sort", "Medium",
    "Quick sort uses divide and conquer by selecting a pivot and partitioning the array so smaller values appear before it and larger values after it. It then recursively sorts the two partitions.",
    ["Choose a pivot element.", "Partition elements around the pivot.", "Place the pivot in its final position.", "Recursively sort both sides.", "Worst-case time is O(N^2), but average time is O(N log N)."],
    ["Choose the final element as pivot.", "Move values smaller than or equal to pivot to the left.", "Place pivot after those values.", "Recursively sort the left and right partitions."],
    "Sort the array in ascending order.", "[10, 7, 8, 9, 1, 5]", "[1, 5, 7, 8, 9, 10]",
    "static int partition(int[] a,int low,int high) { int p=a[high],i=low-1; for(int j=low;j<high;j++) if(a[j]<=p) { i++; int t=a[i];a[i]=a[j];a[j]=t; } int t=a[i+1];a[i+1]=a[high];a[high]=t; return i+1; } static void quickSort(int[] a,int l,int r) { if(l<r) { int p=partition(a,l,r); quickSort(a,l,p-1); quickSort(a,p+1,r); } }",
    "def quick_sort(a):\n    a = a[:]\n    def sort(l, r):\n        if l >= r: return\n        pivot = a[r]\n        i = l-1\n        for j in range(l, r):\n            if a[j] <= pivot:\n                i += 1\n                a[i], a[j] = a[j], a[i]\n        a[i+1], a[r] = a[r], a[i+1]\n        p = i+1\n        sort(l, p-1)\n        sort(p+1, r)\n    sort(0, len(a)-1)\n    return a",
    "int partition(int a[],int l,int r) { int p=a[r],i=l-1; for(int j=l;j<r;j++) if(a[j]<=p) { i++; int t=a[i];a[i]=a[j];a[j]=t; } int t=a[i+1];a[i+1]=a[r];a[r]=t; return i+1; } void quickSort(int a[],int l,int r) { if(l<r) { int p=partition(a,l,r); quickSort(a,l,p-1); quickSort(a,p+1,r); } }",
    "O(N log N) average; O(N^2) worst case", "O(log N) average recursion stack; O(N) worst case", ["Forgetting to put the pivot in its final position.", "Recursing on a range that includes the pivot again.", "Assuming quick sort always runs in O(N log N)."]))

S.append(lesson("sorting", 6, "Counting Sort", "Medium",
    "Counting sort sorts integers by counting how many times each value occurs. It is efficient when the range of input values is not much larger than the number of elements. This version supports non-negative integers.",
    ["Works with integer keys in a known range.", "Count each value's frequency.", "Rebuild the sorted array from the counts.", "Time depends on N and the value range K.", "This simple version does not support negative values."],
    ["Find the maximum value.", "Create a count array from 0 to maximum.", "Count each input value.", "Write each value into the output according to its count."],
    "Sort the non-negative integers.", "[4, 2, 2, 8, 3, 3, 1]", "[1, 2, 2, 3, 3, 4, 8]",
    "static int[] sort(int[] a) { if(a.length==0)return a; int max=0; for(int x:a) { if(x<0)throw new IllegalArgumentException(); max=Math.max(max,x); } int[] count=new int[max+1],out=new int[a.length]; for(int x:a)count[x]++; int k=0; for(int v=0;v<count.length;v++)while(count[v]-->0)out[k++]=v; return out; }",
    "def counting_sort(a):\n    if not a: return []\n    if min(a) < 0: raise ValueError('Only non-negative values supported')\n    count = [0] * (max(a)+1)\n    for x in a: count[x] += 1\n    result = []\n    for value, frequency in enumerate(count):\n        result.extend([value] * frequency)\n    return result",
    "void countingSort(int a[],int n) { if(n==0)return; int max=0; for(int i=0;i<n;i++) { if(a[i]<0)return; if(a[i]>max)max=a[i]; } int count[max+1]; for(int i=0;i<=max;i++)count[i]=0; for(int i=0;i<n;i++)count[a[i]]++; int k=0; for(int v=0;v<=max;v++)while(count[v]--)a[k++]=v; }",
    "O(N + K), where K is the maximum value plus one", "O(K) auxiliary space", ["Using counting sort when the value range is extremely large.", "Forgetting that this implementation supports only non-negative integers.", "Allocating a count array without considering memory limits."]))


def main():
    RESOURCE.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)

    topics = [
        ("searching", "Searching", S[:6]),
        ("sorting", "Sorting", S[6:12])
    ]

    for slug, topic_name, lessons in topics:
        payload = {
            "topicId": f"DSA_{slug.upper()}",
            "topicSlug": slug,
            "topicName": topic_name,
            "lessons": lessons
        }

        for folder in (RESOURCE, PUBLIC):
            path = folder / f"{slug}.json"
            path.write_text(
                json.dumps(payload, indent=2, ensure_ascii=False) + "\\n",
                encoding="utf-8"
            )
            print(f"Created: {path}")

        print(f"{topic_name} lessons: {len(lessons)}")

    print("\\nBATCH 2 COMPLETED")
    print("Total lessons:", len(S[:6]) + len(S[6:12]))
    print("Languages: Java, Python, C")


if __name__ == "__main__":
    if len(S) != 12:
        raise ValueError(f"Expected 12 lessons, but found {len(S)}")
    main()
