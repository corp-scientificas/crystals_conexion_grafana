package main

import (
"context"
"fmt"
"log"
"time"

"github.com/gopcua/opcua"
"github.com/gopcua/opcua/ua"
)

func main() {
	endpoint := "opc.tcp://127.0.0.1:4840"
	ctx := context.Background()

	client, err := opcua.NewClient(endpoint, opcua.SecurityMode(ua.MessageSecurityModeNone))
	if err != nil {
		log.Fatal(err)
	}

	if err := client.Connect(ctx); err != nil {
		log.Fatal(err)
	}
	defer client.Close(ctx)

	fmt.Println("=== Test Laboratory Data ===")
	readNode(ctx, client, "ns=2;s=laboratory_data.pza_licor")
	readNode(ctx, client, "ns=2;s=laboratory_data.pol_azuc")
}

func readNode(ctx context.Context, client *opcua.Client, nodeID string) {
	ctxTO, cancel := context.WithTimeout(ctx, 5*time.Second)
	defer cancel()

	node := client.Node(ua.MustParseNodeID(nodeID))
	val, err := node.Value(ctxTO)
	if err != nil {
		fmt.Printf("ERROR %s: %v\n", nodeID, err)
		return
	}

	fmt.Printf("%s = %v (tipo: %T)\n", nodeID, val.Value(), val.Value())
}
