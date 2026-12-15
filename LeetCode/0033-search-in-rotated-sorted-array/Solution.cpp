class Solution {
public:
    int search(vector<int>& nums, int target) {
      int st=0;
      int end=nums.size()-1;
      while(st<=end){
        int mid=st+(end-st)/2;
        if(nums[mid]==target){
            return mid;
        }
        else if(nums[st]<=nums[mid]){
         if(nums[st]<=target && target<=nums[mid]){//target lies in left side
                end=mid-1;
            }
            else{//right side
                st=mid+1;
            }
        }
        else{
         if(nums[mid]<=target && target<=nums[end]){//target at right side
                st=mid+1;
            }
            else{//left side
                end=mid-1;
            }
        }
      }
      return -1;  
    }
};