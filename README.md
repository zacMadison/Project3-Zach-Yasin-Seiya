# A* Project (DUE DECEMBER 6th)

## TODO
- Create base class for node and edges
	- Node
		- Name
		- Connected Edges
  		- Heuristic to each other node
	- Edges
		- distance
		- connected nodes
- Get road data using Google Maps API (Zach) *Finished*
	- Collect road data for edges between nodes
- Populate Create graph using info from API data *Finish by 20th*
- Find heuristic
	- Run a Breadth/Depth First search on graph to find heuristic from each location to each location
 	- Should be in miles or time, but needs to be uniform
  	- Save heuristic data for each node to JSON (or other format) file to fill nodes with
- Actual A* implementation *Finish by end of month*
- UI (probably tkinter, can use AI) *Finish by due date*
