class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
                
        # Step 2: Initialize graphs and in-degree arrays for both items and groups
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id
        
        # Step 3: Build the graphs based on beforeItems dependencies
        for u in range(n):
            u_group = group[u]
            for v in beforeItems[u]:
                # v must come before u (v -> u)
                v_group = group[v]
                
                # Item level dependency
                item_graph[v].append(u)
                item_indegree[u] += 1
                
                # Group level dependency (only if they belong to different groups)
                if u_group != v_group:
                    group_graph[v_group].append(u_group)
                    group_indegree[u_group] += 1
                    
        # Step 4: Perform Topological Sort on both levels using Kahn's Algorithm
        def topo_sort(nodes, graph, indegree):
            queue = deque([node for node in nodes if indegree[node] == 0])
            ordered = []
            while queue:
                curr = queue.popleft()
                ordered.append(curr)
                for neighbor in graph[curr]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
            return ordered if len(ordered) == len(nodes) else []

        # Sort all items and all group IDs
        all_items = list(range(n))
        all_groups = list(range(group_id))
        
        sorted_items = topo_sort(all_items, item_graph, item_indegree)
        sorted_groups = topo_sort(all_groups, group_graph, group_indegree)
        
        # If either topological sort fails (cycle detected), return an empty list
        if not sorted_items or not sorted_groups:
            return []
            
        # Step 5: Group the sorted items together into their respective sorted groups
        group_to_items = defaultdict(list)
        for item in sorted_items:
            group_to_items[group[item]].append(item)
            
        # Reconstruct final result matching the group ordering
        result = []
        for g_id in sorted_groups:
            result.extend(group_to_items[g_id])
            
        return result
        