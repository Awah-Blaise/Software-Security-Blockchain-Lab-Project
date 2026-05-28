// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

// ✅ SECURE VERSION

contract SecureBank {

    mapping(address => uint256) public balances;

    // Deposit ETH
    function deposit() public payable {
        balances[msg.sender] += msg.value;
    }

    // Secure withdraw function
    function withdraw() public {

        uint256 amount = balances[msg.sender];

        require(amount > 0, "No balance available");

        // ✅ FIX:
        // Update state BEFORE external call
        balances[msg.sender] = 0;

        (bool success, ) = msg.sender.call{value: amount}("");

        require(success, "Transfer failed");
    }

    // View contract balance
    function getContractBalance() public view returns(uint256) {
        return address(this).balance;
    }
}