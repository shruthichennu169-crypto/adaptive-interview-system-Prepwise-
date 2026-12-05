export const arrays = {
  id: "arrays",
  title: "Arrays & Strings",
  concepts: [
    {
      id: "c1",
      title: "What is an Array?",
      explanation: "An array is a contiguous block of memory storing elements of the same type. Each element is accessed via an index starting at 0. Arrays offer O(1) random access but O(n) insertion/deletion in the middle because elements must shift.",
      keyPoints: [
        "Fixed size in most languages (dynamic in JS/Python)",
        "Index-based access: arr[i] in O(1)",
        "Insertion at end: O(1) amortized; at middle: O(n)",
        "Memory is contiguous — cache friendly",
      ],
      code: `// JavaScript Array basics
const arr = [10, 20, 30, 40, 50];

// Access
console.log(arr[0]);       // 10  — O(1)
console.log(arr[arr.length - 1]); // 50

// Insert at end
arr.push(60);              // O(1) amortized

// Insert at index 2
arr.splice(2, 0, 99);      // O(n) — shifts elements

// Delete at index 2
arr.splice(2, 1);          // O(n)

// Iterate
for (let i = 0; i < arr.length; i++) {
  console.log(arr[i]);
}

// Python equivalent
# arr = [10, 20, 30, 40, 50]
# arr.append(60)       # O(1)
# arr.insert(2, 99)    # O(n)
# arr.pop(2)           # O(n)`,
    },
    {
      id: "c2",
      title: "Two Pointer Technique",
      explanation: "Two pointers is a pattern where two indices traverse the array — usually from both ends toward the center, or both moving forward at different speeds. It reduces O(n²) brute-force solutions to O(n).",
      keyPoints: [
        "Works on sorted arrays for pair/triplet problems",
        "Left pointer starts at 0, right at n-1",
        "Move pointers based on comparison with target",
        "Eliminates nested loops — O(n) time",
      ],
      code: `// Two Sum II — sorted array, find pair summing to target
function twoSumSorted(nums, target) {
  let left = 0, right = nums.length - 1;

  while (left < right) {
    const sum = nums[left] + nums[right];
    if (sum === target) return [left, right];
    else if (sum < target) left++;   // need bigger sum
    else right--;                    // need smaller sum
  }
  return [];
}

console.log(twoSumSorted([2, 7, 11, 15], 9)); // [0, 1]

// Reverse a string in-place
function reverseString(s) {
  let l = 0, r = s.length - 1;
  while (l < r) {
    [s[l], s[r]] = [s[r], s[l]];
    l++; r--;
  }
  return s;
}`,
    },
    {
      id: "c3",
      title: "Sliding Window",
      explanation: "Sliding window maintains a contiguous subarray of variable or fixed size. Instead of recomputing the entire window each step, we add the new element and remove the old one — achieving O(n) instead of O(n·k).",
      keyPoints: [
        "Fixed window: size k stays constant",
        "Variable window: expand/shrink based on condition",
        "Track window state with a running sum or hash map",
        "Common for max/min subarray, longest substring problems",
      ],
      code: `// Maximum sum subarray of size k  — O(n)
function maxSumSubarray(arr, k) {
  let windowSum = 0, maxSum = 0;

  // Build first window
  for (let i = 0; i < k; i++) windowSum += arr[i];
  maxSum = windowSum;

  // Slide the window
  for (let i = k; i < arr.length; i++) {
    windowSum += arr[i] - arr[i - k]; // add new, remove old
    maxSum = Math.max(maxSum, windowSum);
  }
  return maxSum;
}

console.log(maxSumSubarray([2,1,5,1,3,2], 3)); // 9

// Longest substring without repeating characters
function lengthOfLongestSubstring(s) {
  const seen = new Map();
  let left = 0, maxLen = 0;

  for (let right = 0; right < s.length; right++) {
    if (seen.has(s[right]) && seen.get(s[right]) >= left) {
      left = seen.get(s[right]) + 1;
    }
    seen.set(s[right], right);
    maxLen = Math.max(maxLen, right - left + 1);
  }
  return maxLen;
}

console.log(lengthOfLongestSubstring("abcabcbb")); // 3`,
    },
    {
      id: "c4",
      title: "Prefix Sum",
      explanation: "A prefix sum array stores cumulative sums so that any subarray sum can be computed in O(1) after O(n) preprocessing. prefix[i] = arr[0] + arr[1] + ... + arr[i-1]. Sum from index l to r = prefix[r+1] - prefix[l].",
      keyPoints: [
        "Preprocessing: O(n) time and space",
        "Range sum query: O(1) after preprocessing",
        "Useful for subarray sum equals k problems",
        "Combine with hash map for O(n) subarray count",
      ],
      code: `// Build prefix sum
function buildPrefix(arr) {
  const prefix = new Array(arr.length + 1).fill(0);
  for (let i = 0; i < arr.length; i++) {
    prefix[i + 1] = prefix[i] + arr[i];
  }
  return prefix;
}

// Range sum [l, r] inclusive — O(1)
function rangeSum(prefix, l, r) {
  return prefix[r + 1] - prefix[l];
}

const arr = [1, 2, 3, 4, 5];
const prefix = buildPrefix(arr);
console.log(rangeSum(prefix, 1, 3)); // 9  (2+3+4)

// Count subarrays with sum = k  — O(n)
function subarraySum(nums, k) {
  const map = new Map([[0, 1]]);
  let count = 0, sum = 0;

  for (const num of nums) {
    sum += num;
    count += (map.get(sum - k) || 0);
    map.set(sum, (map.get(sum) || 0) + 1);
  }
  return count;
}

console.log(subarraySum([1,1,1], 2)); // 2`,
    },
  ],
  problems: [
    { id: 1,  title: "Two Sum",                          difficulty: "Easy",   solved: true,  tags: ["Array","Hash Map"],      description: "Given an array of integers nums and an integer target, return indices of the two numbers that add up to target.", hint: "Use a hash map to store complement of each number." },
    { id: 2,  title: "Best Time to Buy and Sell Stock",  difficulty: "Easy",   solved: true,  tags: ["Array","Greedy"],        description: "Find the maximum profit from buying and selling a stock once. You must buy before you sell.", hint: "Track the minimum price seen so far." },
    { id: 3,  title: "Contains Duplicate",               difficulty: "Easy",   solved: false, tags: ["Array","Hash Set"],      description: "Return true if any value appears at least twice in the array.", hint: "Use a Set to track seen values." },
    { id: 4,  title: "Maximum Subarray",                 difficulty: "Medium", solved: false, tags: ["Array","DP"],            description: "Find the contiguous subarray with the largest sum (Kadane's Algorithm).", hint: "Keep a running sum; reset to 0 when it goes negative." },
    { id: 5,  title: "Product of Array Except Self",     difficulty: "Medium", solved: false, tags: ["Array","Prefix"],        description: "Return an array where each element is the product of all other elements. No division allowed.", hint: "Use left and right prefix product arrays." },
    { id: 6,  title: "3Sum",                             difficulty: "Medium", solved: false, tags: ["Array","Two Pointers"],  description: "Find all unique triplets in the array that sum to zero.", hint: "Sort first, then use two pointers for each fixed element." },
    { id: 7,  title: "Container With Most Water",        difficulty: "Medium", solved: false, tags: ["Array","Two Pointers"],  description: "Find two lines that together with the x-axis form a container holding the most water.", hint: "Two pointers from both ends; move the shorter line inward." },
    { id: 8,  title: "Trapping Rain Water",              difficulty: "Hard",   solved: false, tags: ["Array","Stack"],         description: "Compute how much water can be trapped between bars after raining.", hint: "For each bar, water = min(maxLeft, maxRight) - height[i]." },
    { id: 9,  title: "Sliding Window Maximum",           difficulty: "Hard",   solved: false, tags: ["Array","Deque"],         description: "Return the maximum of each sliding window of size k.", hint: "Use a monotonic deque to track the maximum efficiently." },
    { id: 10, title: "Longest Substring Without Repeating", difficulty: "Medium", solved: false, tags: ["String","Sliding Window"], description: "Find the length of the longest substring without repeating characters.", hint: "Use a sliding window with a hash map tracking last seen index." },
    { id: 11, title: "Valid Anagram",                    difficulty: "Easy",   solved: false, tags: ["String","Hash Map"],     description: "Given two strings s and t, return true if t is an anagram of s.", hint: "Count character frequencies and compare." },
    { id: 12, title: "Group Anagrams",                   difficulty: "Medium", solved: false, tags: ["String","Hash Map"],     description: "Group an array of strings into anagrams.", hint: "Sort each string as the hash map key." },
    { id: 13, title: "Minimum Window Substring",         difficulty: "Hard",   solved: false, tags: ["String","Sliding Window"], description: "Find the minimum window in s that contains all characters of t.", hint: "Expand right pointer; shrink left when window is valid." },
    { id: 14, title: "Subarray Sum Equals K",            difficulty: "Medium", solved: false, tags: ["Array","Prefix Sum"],    description: "Count the number of subarrays that sum to k.", hint: "Use prefix sum with a hash map." },
    { id: 15, title: "Rotate Array",                     difficulty: "Medium", solved: false, tags: ["Array"],                 description: "Rotate an array to the right by k steps in-place.", hint: "Reverse the whole array, then reverse first k and last n-k." },
  ],
};
