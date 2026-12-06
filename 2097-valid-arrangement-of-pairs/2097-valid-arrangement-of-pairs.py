class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)
        
        for start, end in pairs:
            graph[start].append(end)
            out_degree[start] += 1
            in_degree[end] += 1
            
        # Step 2: Find the starting node
        # Default to the first pair's start node if it's an Eulerian circuit
        start_node = pairs[0][0] 
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break
                
        # Step 3: Iterative Hierholzer's Algorithm to find the Eulerian path
        path = []
        stack = [start_node]
        
        while stack:
            curr = stack[-1]
            if graph[curr]:
                # Visit the next available neighbor and remove the edge
                next_node = graph[curr].pop()
                stack.append(next_node)
            else:
                # If no outgoing edges left, this node is part of the path backtracking
                path.append(stack.pop())
                
        # Step 4: Reverse the path and reconstruct the pairs
        path.reverse()
        
        return [[path[i], path[i+1]] for i in range(len(path) - 1)]