from collections import deque
def dfs(maze,start,end):
    rows,cols=len(maze),len(maze[0])
    direction=[(-1,0),(1,0),(0,-1),(0,1),(1,1),(-1,-1),(1,-1),(-1,1)]
    visited=set()
    queue=deque([start[0],start[1],0])
    queue.append(start)
    while queue:
        r ,c, dist = queue.popleft()
        if (r,c) == end:
            return dist
        for dc,dr in direction:
            nr,nc=r+dr,c+dc
            if 0<=nr< rows and 0<=nc<cols and maze[nr][nc]==1 and (nr,nc) not in visited:
                queue.append(nr,nc,dist+1)
                visited.add()
        return -1
maze = [
    [1, 1, 0, 1],
    [0, 1, 1, 0],
    [1, 1, 1, 1],
    [0, 0, 1, 1]
]
start = (0, 0)
end = (3, 3)
distance = dfs(maze, start, end)