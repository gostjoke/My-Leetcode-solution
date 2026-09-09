// 2026/09/09
func largestPerimeter(nums []int) int {
    slices.Sort(nums)
    slices.Reverse(nums)
    for i:=2; i < len(nums); i++ {
        if nums[i-2] < nums[i-1] + nums[i]{
            return nums[i] + nums[i-1] + nums[i-2]
        }
    }
    return 0
}
