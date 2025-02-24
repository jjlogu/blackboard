/////////////////////////////////
// Empty Interface
// Go Playground: https://play.golang.org/p/Y7DPF4Zy4bc
/////////////////////////////////

// EmptyStruct doesn't have any fields, so it doesn't occupy any memory space. It's often used in situations where you just need a signal or a marker without carrying any additional data..

package main

import "fmt"

// https://www.linkedin.com/pulse/golang-empty-structs-mayur-wadekar-mgkdc/

// Set is a set-like data structure using an empty struct
type Set map[string]struct{}

func main() {
	// Create a set
	mySet := make(Set)

	// Add elements to the set
	mySet["apple"] = struct{}{}
	mySet["banana"] = struct{}{}
	mySet["orange"] = struct{}{}

	// Check if an element is in the set
	if _, exists := mySet["banana"]; exists {
		fmt.Println("Banana is in the set!")
	}

	// Print all elements in the set
	for key := range mySet {
		fmt.Println(key)
	}
}
