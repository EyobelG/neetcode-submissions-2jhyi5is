class MedianFinder {
    priority_queue<int> small;                             // max-heap (lower half)
    priority_queue<int, vector<int>, greater<int>> large;  // min-heap (upper half)

public:
    MedianFinder() {}

    void addNum(int num) {
        if (small.empty() || num <= small.top()) {
            small.push(num);
        } else {
            large.push(num);
        }

        // Rebalance so size diff is at most 1
        if (small.size() > large.size() + 1) {
            large.push(small.top());
            small.pop();
        } else if (large.size() > small.size() + 1) {
            small.push(large.top());
            large.pop();
        }
    }

    double findMedian() {
        if (small.size() > large.size()) return small.top();
        if (large.size() > small.size()) return large.top();
        return (small.top() + large.top()) / 2.0;
    }
};