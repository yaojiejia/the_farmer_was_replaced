def sort_col():
	z = 0
	j = 0
	while z < get_world_size():
		for i in range(get_world_size()):
			swapped = False
			for j in range(get_world_size()-i-1):
				if measure() > measure(North):
					swap(North)
					swapped = True
				move(North)
			if not swapped:
				break
			# restart pointer to 0
			for k in range(j+1):
				move(South)
		for b in range(get_pos_y()):
			move(South)
		z += 1
		move(East)
		
def sort_row():
	z = 0
	j = 0
	while z < get_world_size():
		for i in range(get_world_size()):
			swapped = False
			for j in range(get_world_size()-i-1):
				if measure() > measure(East):
					swap(East)
					swapped = True
				move(East)
			if not swapped:
				break
			# restart pointer to 0
			for k in range(j+1):
				move(West)
		z += 1
		move(North)
		for b in range(get_pos_x()):
			move(West)
	
sort_col()
sort_row()
harvest()
	
	