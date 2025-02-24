package main

import (
	"fmt"
)

/*
func work(i chan int) {
	for {
		time.Sleep(1 * time.Second)
		fmt.Println(<-i)
	}
}
func main() {
	ch := make(chan int, 3)
	go work(ch)
	go work(ch)
	go work(ch)
	for i := 1; i <= 20; i++ {
		ch <- i
	}
}
*/
/*

1..20

1
2
3

4
5
6
*/

// Print Odd and Even number with two corotines in sequence

// type unblockSig struct{}

// var es = unblockSig{}

func odd(n int, oddChan, evenChan, done chan bool) {
	for i := 1; i <= n; i += 2 {
		<-oddChan
		fmt.Println(i)
		if n != i { // isEnd?
			evenChan <- true
		}
	}
	done <- true
}

func even(n int, oddChan, evenChan, done chan bool) {
	for i := 2; i <= n; i += 2 {
		<-evenChan
		fmt.Println(i)
		if n != i { // isEnd?
			oddChan <- true
		}
	}
	done <- true
}

func main() {
	done := make(chan bool)
	oddChan := make(chan bool)
	evenChan := make(chan bool)

	defer close(done)
	defer close(oddChan)
	defer close(evenChan)

	n := 20
	go odd(n, oddChan, evenChan, done)
	go even(n, oddChan, evenChan, done)

	if n/2 == 0 {
		evenChan <- true
	} else {
		oddChan <- true
	}

	<-done
	<-done

}
