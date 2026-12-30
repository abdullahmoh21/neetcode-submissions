class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        def dfs(node, adjs, visited, account):
            if node in visited:
                return
            account.append(node)
            visited.add(node)
            for nei in adjs[node]:
                dfs(nei, adjs, visited, account)
            return account

        names = defaultdict(dict)
        for account in accounts:
            adj = names[account[0]]
            root = None
            for email in account[1:]:
                if not root:
                    root = email
                    if root not in adj:
                        adj[root] = []
                    continue
                
                if email in adj:    
                    adj[email].append(root)
                    adj[root].append(email)
                    continue
                else:
                    adj[email] = []
                
                adj[email].append(root)
                adj[root].append(email)
        
        
        res = []
        for name, adjs in names.items():
            visited = set()
            merged_accounts = []
            for node, adj_list in adjs.items():
                account = dfs(node, adjs, visited,[])
                if account:
                    account.sort()
                    account.insert(0, name)
                    merged_accounts.append(account)
            res.extend(merged_accounts)
        return res





[
    [['neet', 'bob@gmail.com', 'neet@gmail.com', 'neet_dsa@gmail.com'], ['neet', 'neetcode@gmail.com']], [['alice', 'alice@gmail.com']]]


