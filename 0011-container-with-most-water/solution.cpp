class Solution {
public:
    int maxArea(vector<int>& height) {
        int right = height.size() - 1;
        int left = 0;
        int max_water = 0;
        while (right > left) {
            int width = right - left;
            int h = min(height[left], height[right]);
            int current_water = width * h;
            max_water = max(max_water, current_water);
            if (height[left] < height[right]) {
                left++;
            } else {
                right--;
            }
        }
        return max_water;
    }
};
