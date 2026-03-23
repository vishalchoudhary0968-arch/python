
# # rows = 5
# # for i in range(0,rows + 1) :
# #     for j in range(i) :
# #         print("* " ,end="")
# #     print()

# # print("--------------------------------------------------------------------------------")


# # rows = 6              #0,1,2,3,4,5
# # for i in range(1,rows) :           
# #     for j in range(i) :
# #         print("* " ,end="")
# #     print()


# # print("--------------------------------------------------------------------------------")

# # #            *
# # #          * *
# # #        * * *
# # #      * * * *
# # #    * * * * *

# # rows = 6              #0,1,2,3,4,5
# # for i in range(1,rows) :       
# #     for k in range(rows-i) :
# #       print("  ",end="")
# #     for j in range(i) :
# #         print(" *" ,end="")
# #     print()

# # print("--------------------------------------------------------------------------------")

# # #       *
# # #      * *
# # #     * * *
# # #    * * * *
# # #   * * * * *
# rows = 6              #0,1,2,3,4,5
# for i in range(1,rows) :       
#     for k in range(rows-i) :
#       print(" ",end="")
#     for j in range(i) :
#         print(" *" ,end="")
#     print()

# print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++=")


# #          * *
# #        * * *
# #      * * * *
# #    * * * * *
# rows = 6              #0,1,2,3,4,5
# for i in range(2,rows) :       
#     for k in range(rows-i) :
#       print("  ",end="")
#     for j in range(i) :
#         print(" *" ,end="")
#     print()

# # print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++=")



# # *  *
# #  *  *  *
# #  *  *  *  *
# #  *  *  *  *  *
# rows = 6
# for i in range(2,rows) :
#    for j in range(i) :
#       print("*",end=" ")
#    print()


# print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++=")

# #         * *
# #       * * *
# #     * * * *
# #   * * * * *

rows = 6
for i in range(2,rows) :
   for k in range(rows - i) :
      print("  ",end="")

   for j in range(i) :
      print("*",end=" ")
   print()


