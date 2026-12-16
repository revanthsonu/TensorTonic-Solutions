def edit_distance(s1: str, s2: str) -> int:
    """
    Returns the minimum number of edits between the strings.
    """
    # Write code here
    if len(s1) < len(s2):
        s1,s2 = s2,s1

    prev = list(range(len(s2) + 1))
    for i,a in enumerate(s1, start = 1):
        curr = [i]+[0]*len(s2)
        for j,b in enumerate(s2, start=1):
            if a == b:
                curr[j] = prev[j-1]
            else:
                curr[j] = 1+ min(
                        prev[j],prev[j-1],curr[j-1]
                    
                )
        prev = curr
    return prev[-1]