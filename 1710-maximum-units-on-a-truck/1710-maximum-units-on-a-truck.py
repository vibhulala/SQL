class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        #sorting on the basis of unitsperbox
        boxTypes.sort(key=lambda x:x[1],reverse=True)
        total_units=0
        for numberOfBoxes,unitsPerBox in boxTypes:
            #selecting boxes according to remaininig capacity 
            boxes = min(numberOfBoxes, truckSize)
            #calculating total size
            total_units+=unitsPerBox*boxes
            #updating the remaining capacity
            truckSize-=boxes
            #now when the truck is full 
            if truckSize==0:
                break
        return total_units 
