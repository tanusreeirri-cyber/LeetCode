class Solution {
public:
    int threeSumClosest(vector<int>& nums, int target) {
    sort(nums.begin(),nums.end());
    int cursum;
    int closesum=nums[0]+nums[1]+nums[2];
   for(int i=0;i<nums.size()-2;i++){
    int j=i+1;
    int k=nums.size()-1;
    while(j<k){
        cursum=nums[i]+nums[j]+nums[k];
    int curdiff=abs(cursum-target);
    int closediff=abs(closesum-target);
    if(cursum==target){
        return cursum;
    }
    else if(curdiff<closediff){
        closesum=cursum;
    }
    else if(cursum>target){
        k--;
    }else{
        j++;
    }
    }
    }
    return closesum;
    }
};