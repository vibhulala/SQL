class Solution {
    public int[] asteroidCollision(int[] asteroids) {
        Deque<Integer> stack = new ArrayDeque<>();
        for(int curr: asteroids){
            boolean alive = true;

            while(alive && !stack.isEmpty() && stack.peek()>0 && curr <0){
                if(stack.peek() < -curr){  // stack.peek chota hai toh op
                    stack.pop();
                }
                else if(stack.peek() == -curr){  // equal wale collision karenge 
                    stack.pop();
                    alive= false;
                }else{ 
                    alive= false;
                }
            }
            if (alive){
                stack.push(curr);
            }
        }

        int[] result = new int[stack.size()];

        for(int i= result.length-1; i>= 0; i--){
            result[i] = stack.pop();
        }
        return result;
    }
}