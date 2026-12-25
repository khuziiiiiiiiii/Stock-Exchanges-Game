#Q4
import numpy as np
pay_mat_prisoner = [[[3,3],[0,2]], 
                    [[2,0],[1,1]]]
def nash_equi(pay_mat):
    nash_p1 = [[0,0], 
               [0,0]]
    nash_p2 = [[0,0], 
               [0,0]]
    for i in range(2):
        if (pay_mat[0][i][0] > pay_mat[1][i][0]):
            nash_p1[i][0] = 1
        elif (pay_mat[0][i][0] < pay_mat[1][i][0]):
            nash_p1[i][1] = 1
        else:
            nash_p1[i][0], nash_p1[i][1] = 1,1

        if (pay_mat[i][0][1] > pay_mat[i][1][1]):
            nash_p2[i][0] = 1
        elif (pay_mat[i][0][1] < pay_mat[i][1][1]):
            nash_p2[i][1] = 1
        else:
            nash_p2[i][0], nash_p2[i][1] = 1,1  

    result = np.logical_and(np.array(nash_p1), np.array(nash_p2))
    print(np.array(pay_mat)[result])
nash_equi(pay_mat)
