def plant_cactus():
	matrix = []
	i = 0
	j = 0
	while i < get_world_size():
		till()
		plant(Entities.Cactus)
		if j < get_world_size()-1:
			if i % 2 == 0:
				move(North)
			else:
				move(South)
					
			j += 1
			
		else:
			move(East)
			j = 0
			i += 1
			j = 0
plant_cactus()
# bubble_sort.sort()
