# Permutation in String with fixed value

def checkPermutation(s1,s2):
    # input
    if len(s1)>len(s2):
        return False
    s1_count=[0]*26
    window_count=[0]*26
    # Count frequencies of s1 and first window of s2
    for i in range(len(s1)):
        s1_count[ord(s1[i])-ord('a')]+=1
        window_count[ord(s2[i])-ord('a')]+=1
        
        if s1_count==window_count:
            return True
    # Slide the window
    for i in range(len(s1),len(s2)):
        # Add the char
        window_count[ord(s2[i])-ord('a')]+=1
        # Remove the char
        window_count[ord(s2[i-len(s1)])-ord('a')]-=1
        
        if s1_count==window_count:
            return True
    return False

# Main
print(checkPermutation('ab','eidbaooo'))